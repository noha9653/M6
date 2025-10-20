import random

def read_question():
    link_Q_A={}
    with open('question.txt','r', encoding='utf-8') as f:
        file=f.readlines()
    for line in file:
        line=line.strip()
        if line.startswith('Q: '):
            question=line.split('Q: ')[1].strip()
        else:
            answer=line.split(';')
            link_Q_A[question]=answer
    return link_Q_A
    
def logic ():
    QnA=read_question()
    score=1
    while True:
        random_question_number=random.randrange(len(QnA))
        keys=list(QnA.keys())
        question=keys[random_question_number]
        answer=QnA[question].copy()
        correct_answer=answer[0]
        random.shuffle(answer)
        print(f'----------Question #{str(score)}----------\n{question}\n-------------------------------')
        for i,option in enumerate(answer):
            n=chr(97+i) #Used to change 0-3 to be a)-d)
            print(f'{n}) {option}')
        guess=input(': ')
        guessed_answer=answer[ord(guess)-97]
        if guessed_answer==correct_answer:
            print('Congrats, you won')
            score+=1
        else:
            print(f'Sadly no, your score was: {str(score*100)}')
            break

logic()