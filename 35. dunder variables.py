#DUNDER VARIABLE
'''
these are predefined special variable with double underscores at the start and end
->created automatically by python

appiecations/use of dunder variable
1)identifying modules
2)track where files are stored
3)provide documentation
4)controls how modules will behave when they are imported

1)__name__
            ->name of the module
            ->if module is Directly executed or is that module executed as result of importing
            ->If the module is Executed directly=> __name__ will be set to '__main__'
            ->If the module is executed as a result of Importing=>__name__ will be set to actual module name

NOTE:- To prevent certain code from executing whenever a module is imported, that
certain code should be placed inside a conditional block
----------------------------------------------------------------------------------------------------------------------
2)__file__
          ->it shows the full path of that module/file is currently being executed at the moment

----------------------------------------------------------------------------------------------------------------------   
3)__package__
            ->it is used by import system which tells to which package the module belongs to
----------------------------------------------------------------------------------------------------------------------
4)__cached__
            ->it stores the full files path of the bytecode generated for that module generated for that module
----------------------------------------------------------------------------------------------------------------------
5)__doc__
            ->it stores the doc string of a module,class,function
            =>doc string -> it is triple quoted string written at very beginning of a module,or class,or function,or method
            ->for documentation pupose and to tell the purpose of that code
            
'''
