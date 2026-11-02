'''
===============================================================================================
                                   PYTHON EXECUTION FLOW
===============================================================================================

 sample.py (Plain Text)
----------│-------------------------------------------------------------
|         ▼                                                            |
┌──────────────┐      Tokenisation      ┌────────────────────┐         |
│    LEXER     │ ─────────────────────► │ Sequence of Tokens │         |
└──────────────┘                        └────────────────────┘         |
|                                              │                       |
|                                              ▼                       |
┌──────────────┐        Parsing         ┌──────────────────────────┐   |
│    PARSER    │ ─────────────────────► │ Abstract Syntax Tree(AST)│   |
└──────────────┘                        └──────────────────────────┘   |
|                                              │                       |
|                                              ▼                       |
┌──────────────┐      Compilation       ┌──────────────────────────┐   |
│   COMPILER   │ ─────────────────────► │ sample.pyc (Bytecode)    │   |
└──────────────┘                        └──────────────────────────┘   |
|                                              │                       |
|                                              ▼                       |
┌──────────────┐     Module Loading     ┌──────────────────────────┐   |
│Module Loader │ ─────────────────────► │      Import System       │   |
└──────────────┘                        └──────────────────────────┘   |
|                                              │                       |
|                                              ▼                       |
|                                   ┌──────────────────┐               |
|                                   │ Python VM (PVM)  │               |
|                                   └──────────────────┘               |
-----------------------------------------------│------------------------
             INTERPRETATION                    ▼
                                    ┌──────────────────┐
                                    │      OUTPUT      │
                                    └──────────────────┘

===============================================================================================
Flow:
sample.py → Lexer → Tokens → Parser → AST → Compiler → Bytecode(.pyc)
          → Module Loader → Import System → Python Virtual Machine(PVM) → Output
===============================================================================================  
'''

'''
PYTHON ARCHITECTURE:->

1)Source file(.py)->it explains How python Executes our program (.py file into Output)

2)Lexing/tokensiation-> breaks the source code into a Sequence of Tokens(...)

3)parsing -> checks if Sequence of tokens is Grammatically valid or not
          -> if valid -> its builds AST(abstract syntax tree)
          ->AST representation of our code in tree like structure

4)Compilation-> process of coverting into AST into Bytecode
            ->Cpython stores bytecode(.pyc files)inside folder named as__pycache__
            ->later it helps in faster loading on same machine and same python version

5)module loading (Import system)
                ->during execution /Importing, loader loads .py file or .pyc file and creates code
                objects in memory
                ->code obj=(compiled Bytecode +metadata) which is executed by PVM
    
6)PVM-> execution engine that runs Bytecode
     -> and generates the outputs

--------------------------------------------------------------------------------------------------------

Qs.why python is platform independent?
->the same.py file can be run on window, linux,mac,or androisd but they should have installed python
interpreter
----------------------------------------------------------------------------------------------------------

PACKAGE Architecture -> explains how python files, folders are structured into a package

MODULE -> single .py file
       -> contains variables, functions,classes
       -> represents a resuable unit of code

2TYPE ->1) Inbuilt modules                        2)Userdefined modules
        ex: keyword,math,random,os,json,pickle    ex:sample.py,demo.pyt
----------------------------------------------------------------------------------------------------------

3 Important keywords used for importing a module and giving alias

1)import 2)as 3)from

1)import -> used to bring/load the entire module/package
        SYNTAX:-> import module_name
->to access anything inside that module, use module_name.member_name

2)as -> used to give alternate name to the module or package.we can alias multiple modules
        SYNTAX:-> import module_name as mn

3)from -> used import a specific members from a module and only the selected members is imported
        SYNTAX-> form module_name import member_name

-------------------------------------------------------------------------------------------------------


=>PACKAGES->A folder that contains multiple modules and it contains __init__.py

Note1: __init__.py file indicates that a particular folder is to be treated as a python package

Note2: when a package or module of that package is imported to another module,__init__.py file
        will be the 1st thing to be executed
        
Note3: any package level initilisation, configuration can be written in __init__.py

'''
