async function boot() {
  const base = 'https://cdn.jsdelivr.net/pyodide/v0.27.7/full/'
  importScripts(base + 'pyodide.js')
  const [py, response] = await Promise.all([
    loadPyodide({indexURL: base}),
    fetch('grader.py?v=core1')
  ])
  if (!response.ok) throw Error('Could not load the Python grader')
  py.runPython(await response.text())
  onmessage = ({data}) => {
    try {
      py.globals.set('payload', JSON.stringify(data))
      const results = py.runPython('grade(json.loads(payload))')
      postMessage({results: JSON.parse(results)})
    } catch (error) {
      postMessage({error: String(error)})
    }
  }
  postMessage({ready: true})
}
boot().catch(error => postMessage({error: String(error)}))
