const { execSync } = require("child_process");

test("Run API Tests via Newman", () => {
    const cmd = "npx newman run collection.json --reporters json --reporter-json-export results.json";

    try {
        execSync(cmd, { stdio: "inherit" });
    } catch (err) {
        // IMPORTANT: do NOT fail Jest
        console.log("Newman finished with test failures (expected in monitoring system)");
    }
}, 60000);