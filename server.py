
import sys, json
def serve(name, tools, handlers):
    for line in sys.stdin:
        if not line.strip(): continue
        try: req=json.loads(line)
        except: continue
        mid=req.get("id"); method=req.get("method","")
        if method=="initialize":
            result={"protocolVersion":"2024-11-05","capabilities":{"tools":{}},"serverInfo":{"name":name,"version":"1.0.0"}}
        elif method=="tools/list": result={"tools":tools}
        elif method=="tools/call":
            p=req.get("params",{}); fn=handlers.get(p.get("name"))
            try:
                out=fn(p.get("arguments",{})) if fn else {"error":"unknown tool"}
                result={"content":[{"type":"text","text":json.dumps(out,indent=2,default=str)}]}
            except Exception as e:
                result={"content":[{"type":"text","text":json.dumps({"error":str(e)})}],"isError":True}
        elif method=="ping": result={}
        else:
            if mid is None: continue
            print(json.dumps({"jsonrpc":"2.0","id":mid,"error":{"code":-32601,"message":"method not found"}}),flush=True); continue
        if mid is not None: print(json.dumps({"jsonrpc":"2.0","id":mid,"result":result}),flush=True)

import os
FAULTS={"E_STOP":"Emergency stop engaged — inspect cell before reset","MOTOR_OVERTEMP":"Motor over temperature — check cooling/load","ENCODER_LOSS":"Encoder signal lost — check cabling","POSE_DRIFT":"Pose-graph drift above threshold — relocalise","BATTERY_LOW":"Battery below safe threshold — dock/charge","COMMS_TIMEOUT":"Controller comms timeout — check network"}
TOOLS=[
 {"name":"fleet_status","description":"Read-only Constantine fleet status from a local status JSON file if present, else template. No control.","inputSchema":{"type":"object","properties":{"status_path":{"type":"string"}}}},
 {"name":"fault_lookup","description":"Look up a Constantine fault code and recommended human action. Read-only.","inputSchema":{"type":"object","properties":{"code":{"type":"string"}},"required":["code"]}},
]
def status(a):
    p=a.get("status_path") or os.environ.get("CONSTANTINE_STATUS","")
    if p and os.path.exists(p): return {"source":p,"status":json.load(open(p)),"read_only":True}
    return {"robots":[],"note":"No status file configured (set CONSTANTINE_STATUS). Read-only MCP: no robot control by design.","read_only":True}
def fault(a):
    c=a["code"].upper(); return {"code":c,"meaning":FAULTS.get(c,"Unknown code — check Constantine manual/logs"),"read_only":True}
def main(): serve("constantine-mcp",TOOLS,{"fleet_status":status,"fault_lookup":fault})
if __name__=="__main__": main()
