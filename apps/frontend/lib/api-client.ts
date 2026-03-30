import { mockAskResponse, mockSections } from "@/lib/mock-data";
import { AskResponse, Citation, SectionMetadata } from "@/lib/types";

const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000";

export async function fetchSections(rfeId: string): Promise<SectionMetadata[]> {
  try {
    const response = await fetch(`${API_BASE_URL}/api/v1/rfe/${rfeId}/sections`, {
      cache: "no-store"
    });
    if (!response.ok) {
      return mockSections;
    }
    return (await response.json()) as SectionMetadata[];
  } catch {
    return mockSections;
  }
}

export async function askQuestion(rfeId: string, question: string): Promise<AskResponse> {
  try {
    const response = await fetch(`${API_BASE_URL}/api/v1/rfe/${rfeId}/ask`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question })
    });
    if (!response.ok) {
      return mockAskResponse;
    }
    return (await response.json()) as AskResponse;
  } catch {
    return mockAskResponse;
  }
}

export async function fetchCitations(responseId: string): Promise<Citation[]> {
  try {
    const response = await fetch(`${API_BASE_URL}/api/v1/responses/${responseId}/citations`, {
      cache: "no-store"
    });
    if (!response.ok) {
      return mockAskResponse.citations;
    }
    const payload = (await response.json()) as { citations: Citation[] };
    return payload.citations;
  } catch {
    return mockAskResponse.citations;
  }
}
