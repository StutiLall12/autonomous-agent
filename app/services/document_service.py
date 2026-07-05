import os
import re
from datetime import datetime

from docx import Document
from docx.shared import Pt


class DocumentService:

    OUTPUT_DIR = "app/output"

    def __init__(self):

        os.makedirs(self.OUTPUT_DIR, exist_ok=True)

    def generate_doc(
        self,
        request: str,
        report: str
    ) -> str:

        document = Document()

        title = document.add_heading(level=1)

        title_run = title.add_run("AI Generated Business Document")
        title_run.bold = True
        title_run.font.size = Pt(20)

        document.add_paragraph()

        document.add_heading("Original Request", level=2)
        document.add_paragraph(request)

        document.add_heading("Generated Document", level=2)

        self._write_content(document, report)

        filename = (
            datetime.now().strftime("%Y%m%d_%H%M%S")
            + ".docx"
        )

        path = os.path.join(
            self.OUTPUT_DIR,
            filename
        )

        document.save(path)

        return path

    def _write_content(
        self,
        document,
        text
    ):

        lines = text.split("\n")

        for line in lines:

            line = line.strip()

            if not line:
                continue

            if line.startswith("#"):

                heading = re.sub(r"^#+", "", line).strip()

                document.add_heading(
                    heading,
                    level=3
                )

            else:

                document.add_paragraph(line)


document_service = DocumentService()