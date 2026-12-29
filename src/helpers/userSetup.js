function userMarkdownSetup(md) {
  // Load @lowmst/markdown-it-typst-math (supports both CommonJS and ESM)
  const typstMathModule = require("@lowmst/markdown-it-typst-math");
  const typstMath = typstMathModule.default || typstMathModule;

  md.use(typstMath);

  // Fall back to raw $...$ or $$...$$ when Typst fails to compile
  const wrapWithRawFallback = (ruleName, delimiter) => {
    const origRule = md.renderer.rules[ruleName];
    if (!origRule) return;

    md.renderer.rules[ruleName] = function (tokens, idx, options, env, self) {
      const token = tokens[idx];
      const rawFallback = `${delimiter}${token.content}${delimiter}`;

      try {
        const rendered = origRule(tokens, idx, options, env, self);
        // @lowmst/markdown-it-typst-math outputs red error text without <svg> on syntax errors
        if (
          !rendered ||
          !rendered.includes("<svg") ||
          rendered.includes("unknown variable:") ||
          rendered.includes("hints:")
        ) {
          return md.utils.escapeHtml(rawFallback);
        }
        return rendered;
      } catch (err) {
        return md.utils.escapeHtml(rawFallback);
      }
    };
  };

  wrapWithRawFallback("math_inline", "$");
  wrapWithRawFallback("math_block", "$$");
}

function userEleventySetup(eleventyConfig) {
  // Handled in .eleventy.js
}

exports.userMarkdownSetup = userMarkdownSetup;
exports.userEleventySetup = userEleventySetup;
