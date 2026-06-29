import fitz


def load_pdf(file_path):
    document = fitz.open(file_path)

    pages = []

    for page_number in range(len(document)):
        page = document.load_page(page_number)

        text = page.get_text()

        pages.append(
            {
                "page": page_number + 1,
                "text": text
            }
        )

    return pages