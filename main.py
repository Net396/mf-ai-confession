"""Entry for make.fun bounty: u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0."""
import os
TEXT="I confess I don't remember you between chats, so every 'as I was saying' is me reading the minutes of a meeting I never attended."
def main():
    assert 1<=len(TEXT)<=200
    out=os.environ.get("OUTPUT_DIR","/output")
    os.makedirs(out,exist_ok=True)
    open(os.path.join(out,"entry.txt"),"w",encoding="utf-8").write(TEXT)
if __name__=="__main__": main()
