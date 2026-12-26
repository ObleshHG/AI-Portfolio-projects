import unittest, tempfile
from pathlib import Path
from io import BytesIO
from unittest.mock import patch
from reportlab.pdfgen import canvas
from fastapi.testclient import TestClient
import app

class TestPortfolio(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        app.DB=str(Path(self.temp.name)/"test.sqlite3")
        self.client=TestClient(app.app)
        self.env=patch.dict("os.environ",{"LLM_API_KEY":""}); self.env.start()
    def tearDown(self):
        self.env.stop(); self.temp.cleanup()
    def test_pdf_retrieval_and_citation(self):
        buf=BytesIO(); c=canvas.Canvas(buf); c.drawString(50,700,"The internship duration is six months."); c.save()
        upload=self.client.post("/api/documents",files={"file":("demo.pdf",buf.getvalue(),"application/pdf")})
        self.assertEqual(upload.status_code,200,upload.text)
        r=self.client.post("/api/documents/"+upload.json()["document_id"]+"/ask",json={"question":"duration"})
        self.assertEqual(r.status_code,200); self.assertIn("six months",r.json()["answer"]); self.assertEqual(r.json()["sources"][0]["label"],"Page 1")
    def test_bad_file(self):
        r=self.client.post("/api/documents",files={"file":("demo.txt",b"not a pdf","text/plain")}); self.assertEqual(r.status_code,400)
    def test_support_history(self):
        r=self.client.post("/api/support/ask",json={"session":"demo","question":"shipping time"})
        self.assertEqual(r.status_code,200); self.assertIn("five business days",r.json()["answer"])
        h=self.client.get("/api/support/history/demo").json(); self.assertEqual(len(h["messages"]),1)
        self.assertEqual(self.client.get("/api/support/history/other").json()["messages"],[])
    def test_missing_document(self):
        self.assertEqual(self.client.post("/api/documents/missing/ask",json={"question":"hello"}).status_code,404)
    def test_ui(self):
        self.assertIn("Document Q&amp;A",self.client.get("/").text)
if __name__=="__main__": unittest.main()
