from langchain_core.runnables import RunnableLambda

step_1 = RunnableLambda(lambda x: f"Numero {x}")

# Another function
def duplicar_texto(texto):
    return [texto] * 2

# Convert to runnable.
step_2 = RunnableLambda(duplicar_texto)

chain = step_1 | step_2

result = chain.invoke(43) 
print(result) # ['Numero 43', 'Numero 43']