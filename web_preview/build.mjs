// Builds a static stlite (Streamlit-on-WebAssembly) preview of the Python app.
import { existsSync, mkdirSync, readdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { dirname, join, relative } from 'node:path'
import { fileURLToPath } from 'node:url'

const project = join(dirname(fileURLToPath(import.meta.url)), '..')
const out = join(project, '..', 'dist')
const STLITE = 'https://cdn.jsdelivr.net/npm/@stlite/browser@1.16.0/build'

const walk = (dir) =>
  readdirSync(dir, { withFileTypes: true }).flatMap((entry) => {
    if (entry.name === '__pycache__') return []
    const full = join(dir, entry.name)
    return entry.isDirectory() ? walk(full) : [full]
  })

// The preview host does not upload .py files, so a local build also saves the
// sources as bundle.json, which the hosted build reads instead.
const bundle = join(project, 'web_preview/bundle.json')
let files = {}
if (existsSync(join(project, 'app.py'))) {
  for (const path of [join(project, 'app.py'), ...walk(join(project, 'dsa_mastery'))]) {
    files[relative(project, path).replaceAll('\\', '/')] = readFileSync(path, 'utf8')
  }
  writeFileSync(bundle, JSON.stringify(files))
} else {
  files = JSON.parse(readFileSync(bundle, 'utf8'))
}

// stlite takes config as options; read them from the same config.toml.
const streamlitConfig = {}
let section = ''
for (const line of readFileSync(join(project, '.streamlit/config.toml'), 'utf8').split('\n')) {
  const header = line.match(/^\[(.+)\]$/)
  const pair = line.match(/^(\w+)\s*=\s*(.+)$/)
  if (header) section = header[1]
  else if (pair) streamlitConfig[`${section}.${pair[1]}`] = JSON.parse(pair[2])
}

const options = {
  entrypoint: 'app.py',
  files,
  streamlitConfig,
  env: { DSA_MASTERY_DB: '/persist/dsa_mastery.db' },
  idbfsMountpoints: ['/persist'],
}
const json = JSON.stringify(options).replaceAll('<', '\\u003c')

const favicon =
  '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#191F2B"/><g stroke="#9B8CFF" stroke-width="2"><path d="M16 9 9 22M16 9l7 13"/></g><g fill="#579BFF"><circle cx="16" cy="9" r="4"/><circle cx="9" cy="22" r="4"/><circle cx="23" cy="22" r="4"/></g></svg>'

const html = `<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>DSA Mastery</title>
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="stylesheet" href="${STLITE}/stlite.css">
<style>
body{margin:0;background:#0B0D12;color:#929AAA;font-family:-apple-system,Inter,sans-serif}
#boot{min-height:100vh;display:grid;place-content:center;text-align:center;gap:8px;padding:24px}
#boot strong{color:#F5F7FA;font-size:1.4rem}
</style>
</head>
<body>
<div id="root"><div id="boot"><strong>DSA Mastery</strong><span id="status">Starting Python in your browser. The first load can take up to a minute.</span></div></div>
<script type="module">
// The preview always opens on the Dashboard, whichever page was reloaded.
if (location.pathname !== '/') history.replaceState(null, '', '/')
try {
  const { mount } = await import('${STLITE}/stlite.js')
  mount(${json}, document.getElementById('root'))
} catch (error) {
  console.error(error)
  document.getElementById('status').textContent = 'The preview could not load. Check your connection and reload.'
}
</script>
</body>
</html>
`

rmSync(out, { recursive: true, force: true })
mkdirSync(out, { recursive: true })
writeFileSync(join(out, 'index.html'), html)
writeFileSync(join(out, 'favicon.svg'), favicon)
// A static host has no router, so give each page URL its own copy for reloads.
const registry = files['dsa_mastery/modules.py']
for (const [, key] of registry.matchAll(/Module\(\s*"([^"]+)"/g)) {
  if (key === 'dashboard') continue
  const folder = join(out, key.replaceAll('_', '-'))
  mkdirSync(folder)
  writeFileSync(join(folder, 'index.html'), html)
}
console.log(`Preview built: ${Object.keys(files).length} source files -> ${out}`)
