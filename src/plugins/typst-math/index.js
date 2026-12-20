const { NodeCompiler } = require("@myriaddreamin/typst-ts-node-compiler");

const compiler = NodeCompiler.create();

function compileTypstMath(code, isDisplay) {
  // Typst requires spaces inside  ...  for display (block) math,
  // and no inner spaces for inline math.
  const wrapped = isDisplay
    ? `#set page(width: auto, height: auto, margin: 4pt)\n#set text(size: 22pt)\n$ ${code.trim()} $`
    : `#set page(width: auto, height: auto, margin: 1pt)\n#set text(size: 22pt)\n$${code.trim()}$`;

  const svg = compiler.svg({ mainFileContent: wrapped });
  const cls = isDisplay ? "typst-math-block" : "typst-math-inline";
  return `<span class="${cls}">${svg}</span>`;
}

module.exports = {
  setupMarkdown(md) {
    // 1. Override inline and \[block\] math rules created by dg-math
    for (const rule of ["math_inline", "math_block"]) {
      const mathjaxFallback = md.renderer.rules[rule];
      const isDisplay = rule === "math_block";

      md.renderer.rules[rule] = function (tokens, idx, options, env, self) {
        const content = tokens[idx].content;
        try {
          return compileTypstMath(content, isDisplay);
        } catch (typstErr) {
          // If it's LaTeX (e.g. \(\frac\)) or invalid Typst, fall back to MathJax
          if (mathjaxFallback) {
            try {
              return mathjaxFallback(tokens, idx, options, env, self);
            } catch (mjErr) {
              return md.utils.escapeHtml(content);
            }
          }
          return md.utils.escapeHtml(content);
        }
      };
    }

    // 2. Also render ```typst fenced code blocks (e.g., CeTZ plots or scripts)
    const defaultFence =
      md.renderer.rules.fence ||
      function (tokens, idx, options, env, self) {
        return self.renderToken(tokens, idx, options);
      };

    md.renderer.rules.fence = function (tokens, idx, options, env, self) {
      const token = tokens[idx];
      if (token.info.trim() === "typst") {
        const preamble = `#set page(width: auto, height: auto, margin: 4pt)\n`;
        try {
          const svg = compiler.svg({
            mainFileContent: preamble + token.content,
          });
          return `<div class="typst-code-block">${svg}</div>`;
        } catch (err) {
          console.error("Typst block compile error:", err);
          return defaultFence(tokens, idx, options, env, self);
        }
      }
      return defaultFence(tokens, idx, options, env, self);
    };
  },
};

