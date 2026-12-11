# python_complete

Python practice from working through advanced Python poics.

"Star if useful"
## Folders 

| Folders | What's inside | 
|--|--|
|`concurrency/`:threads,process and asyncio:flag downloaders,spinners,taxi simulator,char finder |
|`descriptors/`Descriptors and managed attributes:the `bulkfood` version,`model_*`files |
|`dynamic_attr/`| Dynamic attributes,properties and the`osconfeed`JSON data |
|`metaprogramming/`|`evalmeta.py` and `evalsupport.py`|
|`misc/`|Smaller scripts that don't fit elsewhere |

## Running the code 
Some scripts read data files from their own folder,so`cd` into the folder first:

```bash 
cd dynamic_attrs 
python3 osconfeed.py
Python practice projects: concurrent flag downloaders and a schedule data exercise.

## Contents
- [flags2_sequential.py](flags2_sequential.py): downloads  flags one by one
- flags.py: sequential downloads scrips.Some function will be reused by the other scripts
- [flags2_common.py](flags2_common.py): shared helpers
- [schedule2.py](schedule.py): data model
- [tests_schedule1.py](tests_schedule1.py): tests for the schedule code
- [bulkfood_v7.py](https://github.com/1999rc/python_complete/blob/main/bulkfood_v7.py)
- [coroaverager.py](coroaverager.py): coroutine that keeps a running average use of try/finally to perform actions coroutine termination.
- [beginners.py](beginners.py)  
- [coro_exc_demo.py](coro_exc_demo.py)
- [symbols.py](symbols.py) list comrehensoin method in Python
- [tuple_unpack.py](tuple_unpack.py) Tuple unpacking methods and nested tuple unpacking
- [clice.py](slice.py)this sctipt is about indexing slicing Invoice program
:Activating closing demo_exc_handling without an exception
- [bisect.py](bisect.py):
- [array.py](array.py):
- Almost all code in this project work with any Python 3.x compatibale interpreter,including PyPy3 2.4.0 which is compatible with Python 3.2.5 the examples using yiled from and asyncio,which are only available in Python 3.3 or later.
## Run it
```bash
https://github.com/1999rc/python_complete.git

cd python_complete
python3 flags2_sequential.py
