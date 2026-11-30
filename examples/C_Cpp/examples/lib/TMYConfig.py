import json
import os
import re
import sys
sys.path.insert(0, os.path.abspath('.'))

class TMYConfig():
    def __init__(self, path):
        self.__config = None
        if not os.path.exists(path):
            print("Not exist!")
            return
        self.__config = self.__parse(path)

    def __parse(self, path):
        """ Parse a JSON file
            First remove comments and then use the json module package
            Comments look like :
                // ...
            or
                /*
                ...
                */
        """
        # Regular expression for comments, JSON strings are matched first and kept as is,
        # so "//" or "/*" inside a string (e.g. the "//" description key) is not a comment
        comment_re = re.compile(
            r'("(?:\\.|[^"\\])*")|[^\S\n]*/(?:\*.*?\*/[^\S\n]*|/[^\n]*)',
            re.DOTALL
        )
        with open(path) as f:
            content = ''.join(f.readlines())
            ## Remove comments, keep strings
            content = comment_re.sub(lambda m: m.group(1) or '', content)

            # print content
            # Return json file
            return json.loads(content)

    def getConfig(self):
        if self.__config is None:
            return None
        return self.__config

if __name__ == '__main__':
    c = TMYConfig("config/device.conf")
    print(c.getConfig())