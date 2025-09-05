from langchain_google_genai import ChatGoogleGenerativeAI

def load_llm(model_name):

    """Load Large Language Model .
    Args:
        model_name (_type_) : _description_

    Raises:
        ValueError : _description_

    Return:
        _type_: _description_
    """

    if model_name == 'gemini-pro':
        return ChatGoogleGenerativeAI(
            model = model_name,
            temperature = 0.0,
            max_tokens = 1000,
            timeout=30,
        )
    else:
        raise ValueError(
            'Unknown model.\
                Please choose from the following models: gemini-pro'
        )