async function boot(){
  const base='https://cdn.jsdelivr.net/pyodide/v0.27.7/full/'
  importScripts(base+'pyodide.js')
  const py=await loadPyodide({indexURL:base})
  onmessage=({data})=>{
    py.globals.set('payload',JSON.stringify(data))
    try{
      const result=py.runPython(`
import io, contextlib, json, traceback
def grade(request):
    results = []
    for index, (value, expected) in enumerate(request['cases']):
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
                scope = {}
                exec(compile(request['source'], 'solution.py', 'exec'), scope)
                answer = getattr(scope['Solution'](), request['method'])(value)
            ok = type(answer) is int and answer == expected
            detail = buf.getvalue()[:1500] + 'Returned ' + repr(answer)[:150]
        except BaseException:
            ok = False
            detail = traceback.format_exc(limit=-4)[-1300:]
        results.append([ok, detail if index < 3 else ''])
    return json.dumps(results)
grade(json.loads(payload))`)
      postMessage({results:JSON.parse(result)})
    }catch(e){postMessage({error:String(e)})}
  }
  postMessage({ready:true})
}
boot().catch(e=>postMessage({error:String(e)}))
