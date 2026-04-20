/**
 * Frontend bootstrap module.
 *
 * Purpose:
 * - Mount React application in task pane root element.
 */
import React from "react";
import { createRoot } from "react-dom/client";
import App from "./App";

createRoot(document.getElementById("root")).render(<App />);
