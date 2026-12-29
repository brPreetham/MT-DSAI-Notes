function userMarkdownSetup(md) {
  // Load @lowmst/markdown-it-typst-math (supports both CommonJS and ESM)
  const typstMathModule = require("@lowmst/markdown-it-typst-math");
  const typstMath = typstMathModule.default || typstMathModule;

  md.use(typstMath);
}

function userEleventySetup(eleventyConfig) {
  let cachedFaviconHtml = null;

  eleventyConfig.on("eleventy.before", () => {
    cachedFaviconHtml = null;
  });

  // Intercept eleventy-plugin-gen-favicons before .eleventy.js registers it
  const origAddPlugin = eleventyConfig.addPlugin.bind(eleventyConfig);
  eleventyConfig.addPlugin = function (plugin, options) {
    if (plugin && typeof plugin === "function" && plugin.toString().includes("favicons")) {
      eleventyConfig.addNunjucksAsyncShortcode("favicons", async function (src, opts) {
        if (!cachedFaviconHtml) {
          const genFavicons = require("eleventy-plugin-gen-favicons/favicon-gen");
          cachedFaviconHtml = genFavicons(src, {
            outputDir: "./dist",
            ...options,
            ...opts,
          });
        }
        return await cachedFaviconHtml;
      });
      return;
    }
    return origAddPlugin(plugin, options);
  };
}

exports.userMarkdownSetup = userMarkdownSetup;
exports.userEleventySetup = userEleventySetup;
