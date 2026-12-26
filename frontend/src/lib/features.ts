// Feature switches for going live with only Logic and Newton (2026-12-26).
// Ada (the AI tutor) and Assessments are hidden until they are ready.
// To bring one back, set the variable to "true" (in .env.local locally, or
// in the Vercel project's Environment Variables) and rebuild/redeploy.
export const ADA_ENABLED = process.env.NEXT_PUBLIC_ENABLE_ADA === "true";
export const ASSESSMENTS_ENABLED = process.env.NEXT_PUBLIC_ENABLE_ASSESSMENTS === "true";
// The "Upload a PDF worksheet (solves every question)" box in Logic.
export const PDF_SOLVE_ENABLED = process.env.NEXT_PUBLIC_ENABLE_PDF_SOLVE === "true";
