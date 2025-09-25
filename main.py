from typing import Any, List, Dict, Callable
from sys import argv

class CLIWrapper:
    def __init__(self, flag_func_targets: Dict[str, Callable]):
        self.flag_args: Dict[str, Any] = {}

        try:
            last_arg: str = ""
            for i in argv[1:]:
                if ("-" == i[0]) or ("--" == i[:2]):
                    last_arg = i
                    self.flag_args[i] = []

                # Found arguments
                else:
                    self.flag_args.get(last_arg).append(i)
            
            # Calls functions
            for i in self.flag_args:
                (flag_func_targets.get(i))(*self.flag_args.get(i))

        except TypeError as E:
            print(f"No function mapped for flag '{i}'")
            exit() # For sake of simplicity

        except Exception as E:
            print("Failed:", E.__class__.__name__, E)
            exit()

def func_1(*args: Any) -> None:
    print("Func 1 args:", *args)

def main(*args: Any) -> None:
    print("Main args:", *args)

if __name__ == "__main__":
    CLIWrapper({ "-m": main, "-f": func_1 })