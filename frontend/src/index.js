import React from "react";
import { createRoot } from "react-dom/client";
import "./index.css";
import App from "./App";

// react root dom create 
const container = document.getElementById("root");
const root = createRoot(container);
root.render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);
