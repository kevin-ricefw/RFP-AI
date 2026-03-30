export function UploadCard() {
  return (
    <div className="panel">
      <h2 className="text-lg font-semibold">Upload RFE</h2>
      <p className="mt-2 text-sm text-slate-600">
        Placeholder uploader for PDF or DOCX. TODO: connect multipart POST /api/v1/rfe/upload.
      </p>
      <button className="mt-4 rounded-lg bg-brand-700 px-4 py-2 text-sm font-medium text-white hover:bg-brand-900">
        Select Document
      </button>
    </div>
  );
}
