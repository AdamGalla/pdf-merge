import pypdf
import os

# Change the working directory
os.chdir('./pdfs/SNS/WB')

# Create a PdfMerger object
merger = pypdf.PdfWriter()

total_pages = 0

def resolve_page_number(page_object, pages):
    """Find the page number for a given page object."""
    for index, page in enumerate(pages):
        if page == page_object:
            return index + 1  # Convert zero-based index to one-based page number
    return None  # If the page object isn't found


def process_outline(outline, pages, parent=None):
    """Recursively process outline entries."""
    if isinstance(outline, list):
        for item in outline:
            process_outline(item, pages, parent=parent)
    elif isinstance(outline, dict):
        title = outline.get("/Title")
        page_ref = outline.get("/Page")
        if page_ref is not None:
            page_object = page_ref.get_object()
            page_number = resolve_page_number(page_object, pages)
            if title and page_number:
                merger.add_outline_item(title, page_number + total_pages - 1, parent=parent)

# Iterate through all files in the directory
for file in os.listdir():
    if file.endswith(".pdf"):
        pdf_reader = pypdf.PdfReader(file)
        
        top_bookmark = os.path.basename(file[:-4])

        pages = pdf_reader.pages

        top_bookmark_ref = merger.add_outline_item(top_bookmark, total_pages)

        if pdf_reader.outline:
            process_outline(pdf_reader.outline, pages, parent=top_bookmark_ref)

        # Clear bookmarks before appending
        pdf_writer = pypdf.PdfWriter()
        for page in pages:
            pdf_writer.add_page(page)

        # Save the cleared PDF temporarily
        temp_file = f"temp_{file}"
        with open(temp_file, "wb") as temp_pdf:
            pdf_writer.write(temp_pdf)

        # Append the cleared PDF to the merger
        merger.append(temp_file)

        # Remove the temporary file
        os.remove(temp_file)

        total_pages += len(pages)

# Write the combined PDF to a file
merger.write("combined.pdf")
merger.close()
