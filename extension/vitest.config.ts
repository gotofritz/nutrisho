import { mergeConfig } from "vitest/config";

import shared from "./vitest.extension.js";

// The settings are in the shared file. What is only for this extension goes in
// the second argument, and adds to it.
export default mergeConfig(shared, {});
