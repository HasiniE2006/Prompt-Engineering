from bert_score import score
# Reference text
reference = [
"The cat is sitting on the mat."
]
# Generated/Candidate text
candidate = [
"The cat is sitting on the rug."
]
# Calculate BERTScore
precision, recall, f1 = score(
candidate,
reference,
lang="en"
)
# Display results
print("BERTScore Precision:", precision[0].item())
print("BERTScore Recall:", recall[0].item())
print("BERTScore F1:", f1[0].item())
