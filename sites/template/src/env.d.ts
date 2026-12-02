/// <reference types="vite/client" />

// A relative `import type` inside `declare module` is not allowed and silently
// made `brand` an `any`; an import() type keeps it checked.
declare module "virtual:brand" {
  export const brand: import("../../../schema/validate-brand.mjs").BrandFile;
}

interface ImportMetaEnv {
  readonly VITE_FORM_ENDPOINT?: string;
}
