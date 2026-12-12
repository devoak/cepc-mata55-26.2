"""Gera a UML lendo o código-fonte (classes, atributos, métodos). Requer Graphviz.
Uso: python uml/gerar_uml.py"""
import ast
import subprocess
from html import escape
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "uml"


def ler():
    classes, modulos = {}, {}
    for arq in sorted(RAIZ.glob("*.py")):
        if arq.name.startswith(("testes_", "executar_", "demo_")):
            continue
        for no in ast.parse(arq.read_text(encoding="utf-8")).body:
            if isinstance(no, ast.ClassDef):
                classes[no.name] = no
            elif isinstance(no, ast.FunctionDef):
                modulos.setdefault(arq.stem, []).append(no)
    return classes, modulos


def assinatura(f):
    nomes = [a.arg for a in f.args.args if a.arg not in ("self", "cls")]
    padroes = [ast.unparse(d) for d in f.args.defaults]
    for i, padrao in enumerate(reversed(padroes), 1):
        nomes[-i] += f" = {padrao}"
    if f.args.vararg:
        nomes.append("*" + f.args.vararg.arg)
    return f"{f.name}({', '.join(nomes)})"


def membros(c):
    enum = any(ast.unparse(b) == "Enum" for b in c.bases)
    atributos, metodos, vistos = [], [], set()
    for no in c.body:
        if isinstance(no, ast.Assign):
            for alvo in no.targets:
                nome = ast.unparse(alvo)
                if enum:
                    atributos.append(f"{nome} = {ast.unparse(no.value)}")
                elif "=" not in nome and not nome.startswith("do_"):
                    atributos.append(f"<U>+ {escape(nome)} = {escape(ast.unparse(no.value))}</U>")
                else:
                    metodos.append(f"+ {nome}()")
    props = {}
    for no in c.body:
        if not isinstance(no, ast.FunctionDef):
            continue
        deco = [ast.unparse(d) for d in no.decorator_list]
        if "property" in deco:
            props[no.name] = ["abstractmethod" in deco, True]
        elif any(d.endswith(".setter") for d in deco):
            props[no.name][1] = False
        else:
            texto = escape(f"{'-' if no.name.startswith('_') and no.name != '__init__' else '+'} {assinatura(no)}")
            if no.name.startswith("__") and no.name != "__init__":
                texto = "+" + texto[1:]
            if "abstractmethod" in deco:
                texto = f"<I>{texto}</I>"
            if "staticmethod" in deco:
                texto = f"<U>{texto}</U>"
            metodos.append(texto)
        for sub in ast.walk(no):
            if isinstance(sub, ast.Attribute) and isinstance(sub.ctx, ast.Store):
                if ast.unparse(sub.value) == "self" and sub.attr.startswith("_") and sub.attr not in vistos:
                    vistos.add(sub.attr)
                    atributos.append(f"- {sub.attr}")
    for nome, (abstrata, leitura) in props.items():
        t = f"+ {nome} «property»" + (" {readOnly}" if leitura else "")
        atributos.append(f"<I>{escape(t)}</I>" if abstrata else escape(t))
    return atributos, metodos


def caixa(nome, estereotipo, atributos, metodos, cor):
    linhas = lambda itens: "<BR ALIGN='LEFT'/>".join(itens) + "<BR ALIGN='LEFT'/>" if itens else " "
    titulo = f"<B>{nome}</B>"
    if estereotipo:
        titulo = f"«{estereotipo}»<BR/>" + titulo
    return (f'"{nome}" [label=<<TABLE BORDER="0" CELLBORDER="1" CELLSPACING="0" CELLPADDING="5">'
            f'<TR><TD BGCOLOR="{cor}">{titulo}</TD></TR><TR><TD ALIGN="LEFT" BALIGN="LEFT">{linhas(atributos)}</TD></TR>'
            f'<TR><TD ALIGN="LEFT" BALIGN="LEFT">{linhas(metodos)}</TD></TR></TABLE>>];')


def render(nome, corpo, extra="rankdir=TB;"):
    dot = (f'digraph G {{ {extra} nodesep=0.35; ranksep=0.7; bgcolor=white; '
           'node [shape=plain, fontname="Helvetica", fontsize=11]; '
           'edge [fontname="Helvetica", fontsize=10];\n' + "\n".join(corpo) + "\n}")
    (SAIDA / f"{nome}.dot").write_text(dot, encoding="utf-8")
    for fmt, opc in (("pdf", []), ("png", ["-Gdpi=130"])):
        subprocess.run(["dot", f"-T{fmt}", *opc, str(SAIDA / f"{nome}.dot"), "-o", str(SAIDA / f"{nome}.{fmt}")], check=True)


def main():
    classes, modulos = ler()
    dominio = ["Evento", "Exposicao", "ApresentacaoMusical", "ApresentacaoOnline", "Oficina",
               "Participante", "Inscricao", "StatusInscricao", "SistemaCEPC"]
    outras = ["MenuInicial", "InterfaceAdministrador", "InterfaceParticipante", "ConsultaExterna",
              "ServidorConsultaExterna", "TratadorConsulta"]
    faltando = set(classes) - set(dominio) - set(outras)
    assert not faltando, f"classes fora do diagrama: {faltando}"
    ster = {"Evento": "abstract", "StatusInscricao": "enumeration", "SistemaCEPC": "control",
            "MenuInicial": "boundary", "InterfaceAdministrador": "boundary", "InterfaceParticipante": "boundary"}

    def no(n):
        return caixa(n, ster.get(n), *membros(classes[n]), "#dbe8f6" if n in dominio else "#fdf0d5")

    heranca = 'edge [dir=back, arrowtail=onormal, style=solid, label=""];'
    c = [no(n) for n in dominio] + [
        heranca,
        "Evento -> Exposicao; Evento -> ApresentacaoMusical; Evento -> Oficina; ApresentacaoMusical -> ApresentacaoOnline;",
        'SistemaCEPC -> Evento [dir=back, arrowtail=diamond, headlabel="0..*"];',
        'SistemaCEPC -> Participante [dir=back, arrowtail=diamond, headlabel="0..*"];',
        'SistemaCEPC -> Inscricao [dir=back, arrowtail=diamond, headlabel="0..*"];',
        'Evento -> Inscricao [dir=both, arrowtail=odiamond, arrowhead=vee, taillabel="1", headlabel="0..*", constraint=false];',
        'Participante -> Inscricao [dir=both, arrowtail=odiamond, arrowhead=vee, taillabel="1", headlabel="0..*"];',
        'Inscricao -> StatusInscricao [dir=forward, arrowhead=vee, label="status"];',
    ]
    render("1_classes_dominio", c)

    c = [no(n) for n in outras]
    c.append(caixa("SistemaCEPC", "ver diagrama 1", [], [], "#dbe8f6"))
    for mod, funcs in modulos.items():
        c.append(caixa(mod, "module", [], [escape("+ " + assinatura(f)) for f in funcs], "#e7e7e7"))
    c.append(caixa("BaseHTTPRequestHandler", "biblioteca padrão", [], [], "#eeeeee"))
    usa = "[style=dashed, arrowhead=vee]"
    assoc = "[arrowhead=vee]"
    for a, b, estilo in [
        ("main", "MenuInicial", usa), ("main", "ServidorConsultaExterna", usa), ("main", "SistemaCEPC", usa),
        ("MenuInicial", "InterfaceAdministrador", usa), ("MenuInicial", "InterfaceParticipante", usa),
        ("MenuInicial", "SistemaCEPC", assoc), ("InterfaceAdministrador", "SistemaCEPC", assoc),
        ("InterfaceParticipante", "SistemaCEPC", assoc), ("ConsultaExterna", "SistemaCEPC", assoc),
        ("ServidorConsultaExterna", "ConsultaExterna", assoc), ("ServidorConsultaExterna", "TratadorConsulta", usa),
        ("TratadorConsulta", "ConsultaExterna", usa), ("MenuInicial", "entrada", usa),
        ("InterfaceAdministrador", "entrada", usa), ("InterfaceParticipante", "entrada", usa)]:
        c.append(f"{a} -> {b} {estilo};")
    c.append("BaseHTTPRequestHandler -> TratadorConsulta [dir=back, arrowtail=onormal];")
    render("2_classes_interface_integracao", c, "rankdir=LR;")

    def atividade(nome, titulo, passos, arestas):
        corpo = [f'label="{titulo}"; labelloc=t; fontname="Helvetica"; fontsize=14;',
                 'node [shape=box, style="rounded,filled", fillcolor="#dbe8f6"];',
                 'ini [shape=circle, label="", width=0.25, fillcolor=black]; fim [shape=doublecircle, label="", width=0.2, fillcolor=black];']
        for k, rotulo in passos.items():
            forma = ' [shape=diamond, fillcolor="#fdf0d5", label="%s"]' if rotulo.endswith("?") else ' [label="%s"]'
            corpo.append(k + forma % rotulo + ";")
        for a in arestas:
            a, _, r = a.partition(":")
            corpo.append(f'{a} [label="{r}"];')
        render(nome, corpo)

    atividade("3_atividade_admin_cadastrar_exposicao", "Administrador: Cadastrar exposição (HU-A01)",
              {"p": "Escolher perfil Administrador", "c": "Informar código", "u": "Código já usado?",
               "r": "Informar recusa e motivo", "d": "Informar título, data, duração,\\ncapacidade, salas e obras",
               "v": "Dado válido?", "e": "Explicar erro", "s": "SistemaCEPC.cadastrar_evento()", "ok": "Informar sucesso"},
              ["ini->p", "p->c", "c->u", "u->r:sim", "u->d:não", "d->v", "v->e:não", "e->d", "v->s:sim",
               "s->ok", "ok->fim", "r->fim"])
    atividade("4_atividade_participante_inscricao", "Participante: Realizar inscrição (PB16 a PB20)",
              {"p": "Escolher perfil Participante", "c": "Informar código de participante", "k": "Participante cadastrado?",
               "ev": "Informar código do evento", "e": "Evento existe?", "a": "Já tem inscrição ativa?",
               "v": "Há vaga?", "g": "Gerar código e data;\\nregistrar inscrição ativa", "ok": "Mostrar confirmação",
               "x": "Informar motivo da recusa"},
              ["ini->p", "p->c", "c->k", "k->ev:sim", "k->x:não", "ev->e", "e->a:sim", "e->x:não",
               "a->x:sim", "a->v:não", "v->g:sim", "v->x:não", "g->ok", "ok->fim", "x->fim"])

    from pypdf import PdfWriter
    w = PdfWriter()
    for p in sorted(SAIDA.glob("[1-4]_*.pdf")):
        w.append(str(p))
    w.write(str(SAIDA / "UML_final_CEPC.pdf"))


if __name__ == "__main__":
    main()
