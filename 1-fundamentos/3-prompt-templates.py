from langchain_core.prompts import PromptTemplate

template = PromptTemplate(
    # input_variables=["name"], Pelo visto não é mais necessário
    template="Hi, I'm {name}! Tell me a joke with my name!"
)

text = template.format(name="Jonas")

print(text)