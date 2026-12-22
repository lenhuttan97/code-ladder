"""An evaluation loop for a handful of opcodes: enough to run simple functions."""
import dis
import operator

BINARY = {"+": operator.add, "-": operator.sub, "*": operator.mul}
COMPARE = {"<": operator.lt, ">": operator.gt, "==": operator.eq}


def run(function, *arguments, trace=False):
    code = function.__code__
    variables = dict(zip(code.co_varnames, arguments))
    instructions = list(dis.get_instructions(function))
    position = {instruction.offset: index for index, instruction in enumerate(instructions)}
    stack, index = [], 0
    while True:
        instruction = instructions[index]
        index += 1
        name, value = instruction.opname, instruction.argval
        if name in ("RESUME", "NOT_TAKEN"):
            continue
        if name in ("LOAD_FAST", "LOAD_FAST_BORROW"):
            stack.append(variables[value])
        elif name in ("LOAD_FAST_LOAD_FAST", "LOAD_FAST_BORROW_LOAD_FAST_BORROW"):
            stack += [variables[item] for item in value]
        elif name in ("LOAD_CONST", "LOAD_SMALL_INT"):
            stack.append(value)
        elif name == "STORE_FAST":
            variables[value] = stack.pop()
        elif name == "BINARY_OP":
            right, left = stack.pop(), stack.pop()
            stack.append(BINARY[instruction.argrepr.rstrip("=")](left, right))
        elif name == "COMPARE_OP":
            right, left = stack.pop(), stack.pop()
            stack.append(COMPARE[instruction.argrepr.removeprefix("bool(").rstrip(")")](left, right))
        elif name == "POP_JUMP_IF_FALSE":
            if not stack.pop():
                index = position[value]
        elif name in ("JUMP_BACKWARD", "JUMP_FORWARD"):
            index = position[value]
        elif name == "RETURN_VALUE":
            return stack.pop()
        else:
            raise NotImplementedError(name)
        if trace:
            print(f"{name:<34} stack={stack}")
