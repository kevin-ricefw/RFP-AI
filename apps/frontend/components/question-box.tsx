"use client";

import { useState } from "react";

export function QuestionBox({ onAsk }: { onAsk: (question: string) => Promise<void> }) {
  const [question, setQuestion] = useState("");

  return (
    <div className="panel">
      <h3 className="text-lg font-semibold">Ask Question</h3>
      <textarea
        className="mt-3 w-full rounded-lg border border-slate-300 p-3 text-sm"
        rows={4}
        placeholder="What should we address for this section?"
        value={question}
        onChange={(event) => setQuestion(event.target.value)}
      />
      <button
        className="mt-3 rounded-lg bg-brand-700 px-4 py-2 text-sm font-medium text-white hover:bg-brand-900"
        onClick={async () => {
          if (!question.trim()) return;
          await onAsk(question);
          setQuestion("");
        }}
      >
        Ask
      </button>
    </div>
  );
}
