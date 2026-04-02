import streamlit as st
import requests

DEFAULT_API_URL = "http://localhost:8000"


def get_projects(api_url: str):
    response = requests.get(f"{api_url}/projects")
    if response.status_code == 200:
        return response.json()
    return []


def create_project(api_url: str, name: str):
    response = requests.post(f"{api_url}/projects/create", json={"project_name": name})
    return response


def upload_project_document(api_url: str, project_id: str, category: str, file) -> dict:
    files = {"file": (file.name, file.getvalue())}
    data = {"project_id": project_id, "category": category}
    response = requests.post(f"{api_url}/projects/upload-document", data=data, files=files)
    return response


def upload_rfp(api_url: str, file) -> dict:
    files = {"file": (file.name, file.getvalue())}
    response = requests.post(f"{api_url}/upload-rfp", files=files)
    return response


def ask_question(api_url: str, project_id: str, question: str) -> dict:
    response = requests.post(f"{api_url}/ask", json={"project_id": project_id, "question": question})
    return response


def main():
    st.title("RFE / RFP Response Copilot")
    api_url = st.sidebar.text_input("Backend API URL", DEFAULT_API_URL)

    st.header("A. Project Management")
    projects = get_projects(api_url)
    project_options = [project["project_id"] for project in projects]

    selected_project = st.selectbox("Select existing project", [""] + project_options)
    new_project_name = st.text_input("New project name")
    if st.button("Create project"):
        if not new_project_name.strip():
            st.error("Please enter a project name.")
        else:
            response = create_project(api_url, new_project_name.strip())
            if response.status_code == 200:
                st.success("Project created successfully.")
            else:
                st.error(response.text)

    st.markdown("---")
    st.header("B. Upload Project Documents")
    project_for_upload = st.selectbox("Project for document upload", [""] + project_options, key="upload_project")
    category = st.selectbox("Document category", ["docs", "compliance", "certifications", "glossary"])
    project_file = st.file_uploader("Upload a project document")
    if st.button("Upload document"):
        if not project_for_upload:
            st.error("Choose a project first.")
        elif not project_file:
            st.error("Choose a file to upload.")
        else:
            response = upload_project_document(api_url, project_for_upload, category, project_file)
            if response.status_code == 200:
                st.success("Project document uploaded successfully.")
            else:
                st.error(response.text)

    st.markdown("---")
    st.header("C. Upload RFP / RFE")
    rfp_file = st.file_uploader("Upload a PDF or DOCX file", type=["pdf", "docx"] , key="rfp_upload")
    if st.button("Upload RFP/RFE"):
        if not rfp_file:
            st.error("Choose an RFP/RFE file first.")
        else:
            response = upload_rfp(api_url, rfp_file)
            if response.status_code == 200:
                result = response.json()
                st.success(f"Uploaded {result['filename']} and extracted sections.")
                for section in result["sections"]:
                    st.subheader(section["section_title"])
                    st.write(section["section_text"])
            else:
                st.error(response.text)

    st.markdown("---")
    st.header("D. Ask Question")
    project_for_qa = st.selectbox("Project for question", [""] + project_options, key="qa_project")
    question_text = st.text_area("Question to ask about this project")
    if st.button("Ask question"):
        if not project_for_qa:
            st.error("Choose a project for the question.")
        elif not question_text.strip():
            st.error("Type a question first.")
        else:
            response = ask_question(api_url, project_for_qa, question_text.strip())
            if response.status_code == 200:
                answer = response.json()
                st.subheader("Mock response")
                st.write(answer["draft_response"])
                st.write(f"Support status: {answer['support_status']}")
                st.write(f"Confidence: {answer['confidence']}")
                st.write("### Citations")
                for citation in answer["citations"]:
                    st.write(f"- **{citation['source']}**: {citation['text']}")
                st.write("### Gaps")
                for gap in answer["gaps"]:
                    st.write(f"- {gap}")
            else:
                st.error(response.text)


if __name__ == "__main__":
    main()
