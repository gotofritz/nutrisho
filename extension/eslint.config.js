// The rules are in the shared files. What is only for this extension goes
// before ...last, which turns off what Prettier decides.
import { domain, extension } from "./eslint.extension.js";
import { first, last } from "./eslint.shared.js";

export default [
  ...first,
  ...extension,
  // `src/platform/` is not here: it is the adapter layer, and the only place
  // `browser.*` is reached. `src/nutrisho/` and `src/models/` are adapters too,
  // whose outside edge is `fetch`, with what they need from the browser injected.
  domain([
    "src/core/**/*.ts",
    "src/manifest/**/*.ts",
    "src/messaging/**/*.ts",
    "src/models/**/*.ts",
    "src/nutrisho/**/*.ts",
  ]),
  ...last,
];
