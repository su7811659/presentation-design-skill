// Shared by the offline renderer and browser evals. Never install on the user's behalf.
module.exports = async function launchChromium() {
  let chromium;
  try {
    ({ chromium } = require('playwright'));
  } catch (error) {
    if (error.code !== 'MODULE_NOT_FOUND') throw error;
    console.error('Cannot load Playwright. Run these commands from the skill root\n' +
      '  npm install --no-save playwright\n  npx playwright install chromium\n' +
      'See references/production.md for setup.');
    process.exit(1);
  }
  try {
    return await chromium.launch();
  } catch (error) {
    if (!/Executable doesn't exist|playwright install/i.test(error.message)) throw error;
    console.error('Playwright cannot find Chromium. Run\n  npx playwright install chromium\n' +
      'See references/production.md for setup.');
    process.exit(1);
  }
};
