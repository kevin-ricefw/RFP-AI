export type SectionMetadata = {
  section_id: string;
  section_key: string;
  title: string;
  status: string;
};

export type Citation = {
  citation_id: string;
  source_label: string;
  excerpt: string;
  locator: string;
  confidence: string;
};

export type AskResponse = {
  response_id: string;
  answer: string;
  citations: Citation[];
};
