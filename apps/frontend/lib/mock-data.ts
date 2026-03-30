import { AskResponse, SectionMetadata } from "@/lib/types";

export const MOCK_RFE_ID = "rfe_mock_001";

export const mockSections: SectionMetadata[] = [
  { section_id: "sec_1", section_key: "1.1", title: "Project Overview", status: "parsed" },
  {
    section_id: "sec_2",
    section_key: "2.3",
    title: "Technical Requirements",
    status: "ready"
  },
  {
    section_id: "sec_3",
    section_key: "4.2",
    title: "Timeline and Milestones",
    status: "needs-response"
  }
];

export const mockAskResponse: AskResponse = {
  response_id: "resp_mock_001",
  answer:
    "Mock answer: propose a phased implementation plan with security controls, acceptance criteria, and measurable delivery checkpoints.",
  citations: [
    {
      citation_id: "cit_1",
      source_label: "Past Performance Summary",
      excerpt: "Successfully delivered similar scope in 14 weeks.",
      locator: "pps.pdf#p=3",
      confidence: "high"
    },
    {
      citation_id: "cit_2",
      source_label: "Delivery SOP",
      excerpt: "QA gate included at each milestone closure.",
      locator: "sop.docx#section=qa",
      confidence: "medium"
    }
  ]
};
