import json,socket,sys
class EC:
    def __init__(s,port=47999):
        s.s=socket.create_connection(("127.0.0.1",port)); s.f=s.s.makefile("rwb"); s.i=0
    def call(s,method,**params):
        s.i+=1; s.f.write((json.dumps({"id":s.i,"method":method,"params":params})+"\n").encode()); s.f.flush()
        r=json.loads(s.f.readline()); return r
    def ex(s,command,**params): return s.call("engine.execute",command=command,params=params)
if __name__=="__main__":
    e=EC(); print(json.dumps(e.call(sys.argv[1],**json.loads(sys.argv[2] if len(sys.argv)>2 else "{}")),ensure_ascii=False)[:4000])
