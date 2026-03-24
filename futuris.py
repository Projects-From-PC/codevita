import sys

def get_value(arg, vrs):
    arg = arg.strip()
    if arg.lstrip('-').isdigit():
        return int(arg)
    else:
        return vrs.get(arg, 0)

def solve():
    data = []
    while True:
        line = sys.stdin.readline()
        if not line:
            break
        line = line.strip()
        if line == "":
            continue
        data.append(line)
        if len(data) >= 2 and all(x.isalpha() for x in data[-2].split()) and all(y.lstrip("-").isdigit() for y in data[-1].split()):
            break

    if len(data) < 3:
        return

    code = data[:-2]
    vn = data[-2].split()
    vv = list(map(int, data[-1].split()))
    vrs = {vn[i]: vv[i] for i in range(len(vn))}

    pc = 0
    stack = []

    while pc < len(code):
        line = code[pc].strip()

        execute = True
        for blk in stack:
            if blk['type'] == 'if':
                if blk['branch'] == "Yes" and not blk['result']:
                    execute = False
                if blk['branch'] == "No" and blk['result']:
                    execute = False
            elif blk['type'] == 'for' and not blk['active']:
                execute = False

        if line.startswith("for "):
            parts = line.split()
            var = parts[1]
            st = get_value(parts[2], vrs)
            en = get_value(parts[3], vrs)
            active = (st <= en) if execute else False
            if execute:
                vrs[var] = st
            stack.append({"type":"for", "pc":pc, "var":var, "end":en, "active":active})
            pc += 1
            continue

        if line.startswith("if "):
            cond = line.split(None,1)[1]
            result = False
            if execute:
                if "==" in cond: op="=="
                elif "!=" in cond: op="!="
                elif "<" in cond: op="<"
                elif ">" in cond: op=">"
                a, b = cond.split(op)
                a = get_value(a, vrs)
                b = get_value(b, vrs)
                result = eval(f"{a}{op}{b}")
            stack.append({"type":"if","result":result,"branch":None})
            pc += 1
            continue

        if line == "Yes":
            if stack and stack[-1]["type"]=="if":
                stack[-1]["branch"]="Yes"
            pc += 1
            continue

        if line == "No":
            if stack and stack[-1]["type"]=="if":
                stack[-1]["branch"]="No"
            pc += 1
            continue

        if line.startswith("print"):
            if execute:
                val = line.split()[1]
                print(get_value(val, vrs),end='\n')
            pc += 1
            continue

        if line == "end":
            blk = stack.pop()
            if blk["type"] == "for" and blk["active"]:
                vrs[blk["var"]] += 1
                if vrs[blk["var"]] <= blk["end"]:
                    stack.append(blk)
                    pc = blk["pc"]
            pc += 1
            continue

        pc += 1

solve()
