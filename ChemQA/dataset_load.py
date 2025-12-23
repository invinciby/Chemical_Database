from datasets import load_dataset

ds = load_dataset("shangzhu/ChemQA")
"""
DatasetDict({
    train: Dataset({
        features: ['image', 'question', 'choices', 'label', 'description', 'id'],
        num_rows: 66166
    })
    valid: Dataset({
        features: ['image', 'question', 'choices', 'label', 'description', 'id'],
        num_rows: 9486
    })
    test: Dataset({
        features: ['image', 'question', 'choices', 'label', 'description', 'id'],
        num_rows: 9480
    })
})
"""

que = ds['train']['question'][:1]
for i , question in enumerate(que):
    print(f"Question {i}: {question}")
    
ans = ds['train']['choices'][:1]
for i , choice in enumerate(ans):
    print(f"Answer {i}: {choice}")
    
img = ds['train']['image'][:1]
print(img)

lab = ds['train']['label'][:1]
for i , l in enumerate(lab):
    print(f"Answer {i}: {l}")
    
dec = ds['train']['description'][:1]
for i , description in enumerate(dec):
    print(f"Answer {i}: {description}")