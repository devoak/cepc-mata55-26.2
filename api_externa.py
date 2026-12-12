"""Interface HTTP somente de leitura para outros sistemas (PB31, PB32, enunciado 3.5)."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from urllib.parse import unquote, urlparse

from consulta_externa import ConsultaExterna


class TratadorConsulta(BaseHTTPRequestHandler):
    """GET /eventos/{codigo} e GET /eventos/{codigo}/vagas. Outros métodos são recusados."""

    def do_GET(self):
        partes = [unquote(p) for p in urlparse(self.path).path.split("/") if p]
        consulta = self.server.consulta
        try:
            if len(partes) == 2 and partes[0] == "eventos":
                dados = consulta.consultar_dados_basicos_evento(partes[1])
                dados["data_realizacao"] = dados["data_realizacao"].isoformat()
            elif len(partes) == 3 and partes[0] == "eventos" and partes[2] == "vagas":
                dados = {
                    "quantidade_vagas": consulta.consultar_quantidade_vagas(partes[1]),
                    "existe_vaga": consulta.existe_vaga(partes[1]),
                }
            else:
                return self._responder(404, {"erro": "rota não encontrada."})
        except ValueError as erro:
            return self._responder(404, {"erro": str(erro)})
        self._responder(200, dados)

    def _recusar(self):
        self._responder(405, {"erro": "consulta externa é somente de leitura."})

    do_POST = do_PUT = do_PATCH = do_DELETE = _recusar

    def _responder(self, status, corpo):
        conteudo = json.dumps(corpo, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(conteudo)))
        self.end_headers()
        self.wfile.write(conteudo)

    def log_message(self, formato, *args):
        pass  # não mistura registros do servidor com os menus


class ServidorConsultaExterna:
    """Executa o servidor em segundo plano, lendo os mesmos dados em memória da aplicação."""

    def __init__(self, sistema, porta=8000):
        self._servidor = ThreadingHTTPServer(("127.0.0.1", porta), TratadorConsulta)
        self._servidor.consulta = ConsultaExterna(sistema)
        self._thread = Thread(target=self._servidor.serve_forever, daemon=True)

    @property
    def endereco(self):
        host, porta = self._servidor.server_address[:2]
        return f"http://{host}:{porta}"

    def iniciar(self):
        self._thread.start()

    def parar(self):
        self._servidor.shutdown()
        self._servidor.server_close()
