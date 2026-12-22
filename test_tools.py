from tools import web_search, subtract

result = web_search.invoke({
    "query": "compare Stadium A and Stadium B"
})

print(result)

difference = subtract.invoke({
    "a": 50000,
    "b": 35000
})

print(difference)