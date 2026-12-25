// SPDX-License-Identifier: GPL-3.0-only
// Loads jianzipu.js, the plugin's list of characters and their spellings, outside QML
const fs = require("fs"), path = require("path"), vm = require("vm")
const src = fs.readFileSync(path.join(__dirname, "jianzipu.js"), "utf8").replace(".pragma library", "")
const ctx = vm.createContext({})
vm.runInContext(src, ctx)
module.exports = ctx
