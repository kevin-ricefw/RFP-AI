"use client";

import { useState } from "react";

import { CitationPanel } from "@/components/citation-panel";
import { QuestionBox } from "@/components/question-box";
import { ResponsePanel } from "@/components/response-panel";
import { askQuestion } from "@/lib/api-client";
import { mockAskResponse } from "@/lib/mock-data";

export function WorkspaceShell({ rfeId }: { rfeId: string }) {
  const [answer, setAnswer] = useState(mockAskResponse.answer);
  const [citations, setCitations] = useState(mockAskResponse.citations);

  return (
    <div className="grid gap-4 xl:grid-cols-2">
      <div className="space-y-4">
        <QuestionBox
          onAsk={async (question) => {
            const response = await askQuestion(rfeId, question);
            setAnswer(response.answer);
            setCitations(response.citations);
          }}
        />
        <ResponsePanel answer={answer} />
      </div>
      <CitationPanel citations={citations} />
    </div>
  );
}
