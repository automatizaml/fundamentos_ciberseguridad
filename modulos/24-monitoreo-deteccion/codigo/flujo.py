"""Analiza flujos de ejemplo (no paquetes ni captura) contra matriz permitida."""
ALLOWED={("proxy","api",8443),("api","db",5432),("worker","storage",443)}
def review(rows):
    return [{"id":r["id"],"status":"EXPECTED" if (r["src"],r["dst"],r["port"]) in ALLOWED else "REVIEW"} for r in rows]
def demo():return review([dict(id="f1",src="api",dst="db",port=5432),dict(id="f2",src="worker",dst="db",port=5432)])
if __name__=="__main__":print(demo())
