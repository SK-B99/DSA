from fastapi import FastAPI
from pydantic import BaseModel
from typing import List




app = FastAPI()

class NumberList(BaseModel):
    numbers:List[int]
    target:int =None

class PairResult(BaseModel):
    pairs: List[List[int]]
    comparisons_made:int


@app.get("/shipment")
def read_root():
    return{"status": "server running "}


@app.post("/find-pairs", response_model=PairResult)
def find_pairs_nested_loops(data: NumberList):
    numbers=data.numbers
    target=data.target

    pairs=[]
    num_map={}#delete this line when running n^2
    comparisons=0

    

    #refactored
    for num in numbers:
        complement=target-num
        comparisons+=1

        if complement in num_map:
            pairs.append([complement,num])
        num_map[num]=True
    return{
        "pairs": pairs,
        "comparisons_made":comparisons
    }
    #first code
    #for i in range(len(numbers)):
        #for j in range(i + 1, len(numbers)):
            #comparisons +=1
            #if numbers[i] + numbers[j] == target:
             #   pairs.append([numbers[i], numbers[j]])
    #return{
        #"pairs": pairs,
        #"comparisons_made":comparisons
    #}




