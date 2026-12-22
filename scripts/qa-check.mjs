import { access, readdir, readFile } from 'node:fs/promises'
import path from 'node:path'

const root = process.cwd()
const sourceRoot = path.join(root, 'src')
const errors = []

async function walk(directory) {
  const entries = await readdir(directory, { withFileTypes: true })
  const files = []
  for (const entry of entries) {
    const target = path.join(directory, entry.name)
    if (entry.isDirectory()) files.push(...await walk(target))
    else files.push(target)
  }
  return files
}

async function existsImport(basePath) {
  const candidates = [
    basePath,
    `${basePath}.js`,
    `${basePath}.mjs`,
    `${basePath}.vue`,
    `${basePath}.css`,
    path.join(basePath, 'index.js'),
    path.join(basePath, 'index.vue'),
  ]
  for (const candidate of candidates) {
    try {
      await access(candidate)
      return true
    } catch {
      // Try the next supported local module extension.
    }
  }
  return false
}

const files = await walk(sourceRoot)
const vueFiles = files.filter((file) => file.endsWith('.vue'))

for (const file of vueFiles) {
  const source = await readFile(file, 'utf8')
  const script = source.match(/<script[^>]*>([\s\S]*?)<\/script>/)?.[1] ?? ''
  const template = source.match(/<template[^>]*>([\s\S]*?)<\/template>/)?.[1] ?? ''
  const imported = new Set()

  for (const match of script.matchAll(/import\s+([A-Za-z_$][\w$]*)\s+from\s+['"][^'"]+['"]/g)) {
    imported.add(match[1])
  }
  for (const match of script.matchAll(/import\s*\{([\s\S]*?)\}\s*from\s*['"][^'"]+['"]/g)) {
    for (const item of match[1].split(',')) {
      const name = item.trim().split(/\s+as\s+/).at(-1)?.trim()
      if (name) imported.add(name)
    }
  }

  for (const match of template.matchAll(/<([A-Z][A-Za-z0-9]*)\b/g)) {
    const componentName = match[1]
    if (!['RouterLink', 'RouterView'].includes(componentName) && !imported.has(componentName)) {
      errors.push(`${path.relative(root, file)}: template component <${componentName}> is not imported`)
    }
  }

  for (const match of script.matchAll(/import\s+(?:[\s\S]*?\s+from\s+)?['"]([^'"]+)['"]/g)) {
    const specifier = match[1]
    if (!specifier.startsWith('.')) continue
    const resolved = path.resolve(path.dirname(file), specifier)
    if (!await existsImport(resolved)) {
      errors.push(`${path.relative(root, file)}: local import not found: ${specifier}`)
    }
  }
}

const html = await readFile(path.join(root, 'index.html'), 'utf8')
if (!/<meta\s+name="viewport"/i.test(html)) errors.push('index.html: viewport meta tag is missing')
if (!/<html[^>]*lang="fa"[^>]*dir="rtl"/i.test(html)) errors.push('index.html: Persian RTL document metadata is missing')

const globalCss = await readFile(path.join(sourceRoot, 'assets/styles/main.css'), 'utf8')
const analysisCss = await readFile(path.join(sourceRoot, 'assets/styles/new-analysis.css'), 'utf8')
if (!/data-theme=['"]dark['"]/.test(globalCss)) errors.push('main.css: dark theme styles are missing')
if (!/@media\s*\([^)]*max-width/i.test(globalCss)) errors.push('main.css: responsive breakpoints are missing')
if (!/@media\s*\([^)]*max-width/i.test(analysisCss)) errors.push('new-analysis.css: responsive breakpoints are missing')
if (!/prefers-reduced-motion/i.test(globalCss)) errors.push('main.css: reduced-motion support is missing')

if (errors.length) {
  console.error('Frontend source QA failed:')
  for (const error of errors) console.error(`- ${error}`)
  process.exitCode = 1
} else {
  console.log(`Frontend source QA passed: ${vueFiles.length} Vue components, local imports, document metadata, themes and responsive styles checked.`)
}
