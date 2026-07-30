import mimetypes
import json

METHODS = ['GET', 'POST', 'PUT', 'OPTIONS', 'PATCH', 'DELETE']
STATUS = {
    200: "OK",
    404: "NOT FOUND",
    500: "SERVER ERROR"
}



def parseRequest(data):
    try:
        method = ''
        route = '/'
        version = 'HTTP/1.1'
        
        parsedData = data.decode()
        parsedData = parsedData.split('\n')

        for d in parsedData:
            block = d.split(' ')
            method = block[0] or '' 
            if(method in METHODS):
                route = block[1]
                version = block[2].strip()
                break;

        return method, route, version
    except Exception as e:
        print("Erro na execução:")
        print(e)
        
        return method, '/error', 'HTTP/1.1' 



def makeResponse(version, code, contentType, body):
    content_length = len(body.encode('utf-8'))
    res = f"{version} {code} {STATUS[code]}\r\n"
    res += f"Content-Type: {contentType}\r\n"
    res += f"Content-Length: {content_length}\r\n"
    res += f"\r\n"
    res += f"{body}"
    return res

def parseResponse(method, route, version):
    with open('./routes.json', 'r', encoding='utf-8') as fileRoutes:
            routes = json.load(fileRoutes) 

    try: 
        path = routes.get(route)

        if not path:
            path = routes.get('/notfound')

        f = open(path)
        tipo_mime, encoding = mimetypes.guess_type(path)
        res = makeResponse(version, 200, tipo_mime,f.read())
        f.close()
        return res
    except:
        return makeResponse(version, 500, 'textplain', 'Res: Internal server error')

