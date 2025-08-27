from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.prompts import base
from pydantic import Field
mcp = FastMCP("DocumentMCP", log_level="ERROR")
from mcp.server.fastmcp.prompts import base  # Fixed import path

docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}

# TODO: Write a tool to read a doc
@mcp.tool(
    name= 'read_doc',
    description="Read the contents of a document and return it as a string. "
)
def read_doc(doc_id:str = Field(description='The ID of the document to read')):
    if doc_id not in docs:
        raise ValueError(f"Document with ID '{doc_id}' not found.")
    
    return docs[doc_id]


@mcp.prompt( 
    name="format",
    description="Rewrite the given document content in markdown format.",
)
def format_document(
    doc_id: str = Field(description="ID of the document to format"),
) -> list[base.Message]:
    prompt = f"""
    Your goal is to reformat a document to be written with markdown syntax.

    The id of the document you need to reformat is: 
    <document_id>{doc_id}</document_id>

    Add in headers, bullet points, tables, etc as necessary. Feel free to add in structure.
    Use the 'edit_doc' tool to edit the document.
    """
    return [base.UserMessage(prompt)]

@mcp.tool(
    name='edit_doc',
    description="Edit a document by replacing a string in the document content with another string."
)
def edit_doc(
    doc_id: str = Field(description='The ID of the document to edit'),  # Fixed typo
    old_string: str = Field(description='The text to be replaced. Must match exactly, include whitespace.'),
    new_string: str = Field(description='The new text to insert in place of the old text.')
): 
    if(doc_id not in docs):
        raise ValueError(f"Document with ID '{doc_id}' not found.")
    
    docs[doc_id] = docs[doc_id].replace(old_string,new_string)


# TODO: Write a resource to return all doc id's
@mcp.resource(
    "docs://documents",
    mime_type="application/json"
)
# TODO: Write a resource to return the contents of a particular doc
def list_docs() -> list[str]:
    return list(docs.keys())
# TODO: Write a prompt to rewrite a doc in markdown format
@mcp.resource(
    "docs://documents/{doc_id}",
    mime_type="text/plain"
)
def get_doc(doc_id:str ) ->str:
    if doc_id not in docs: 
        raise ValueError(f"Document with ID '{doc_id}' not found.")
    return docs[doc_id]

# TODO: Write a prompt to summarize a doc


if __name__ == "__main__":
    mcp.run(transport="stdio")
