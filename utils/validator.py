def validate(text):

    if len(text)==0:
        raise Exception("Input Empty")

    if len(text)>5000:
        raise Exception("Too Large")

    return text