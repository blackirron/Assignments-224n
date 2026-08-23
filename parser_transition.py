ROOT = "ROOT"

class PartialParser(object):
	def __init__(self, sentence):
		self.stack = [ROOT]
		self.buffer = sentence[:]
		self.dependencies = []
	
	def parse_step(self, transition):

		if transition == "S":
			self.stack.append(self.buffer.pop(0))

		elif transition == "LA":
			self.dependencies.append((self.stack[-1], self.stack[-2]))
			self.stack.pop(-2)

		elif transition == "RA":
			self.dependencies.append((self.stack[-2], self.stack[-1]))
			self.stack.pop(-1)

		else:
			 print("Invalid transition entry")

	def minbatch_parse(sentences, model, batch_size):
		partial_parses = [PartialParser(sentence) for sentence in sentences]
		unfinished_parses = partial_parses[:]
		
		while unfinished_parses:
			minibatch = unfinished_parses[:batch_size]
			transitions = model.predict(minibatch)
			
			for partial_parse, transition in zip(minibatch, transitions):
				parse_step(minibatch, transition)
				
			unfinished_parses = [
				partial_parse
				for partial_parse in unfinished_parses
				if partial_parse.buffer
				or len(partial_parse.stack) > 1
			]

		return [partial_parse.dependencies for partial_parse in partial_parses]







# Test sentence
sentence = ["I", "go"]

parser = PartialParser(sentence)

print("Initial:")
print("Stack:", parser.stack)
print("Buffer:", parser.buffer)
print("Dependencies:", parser.dependencies)

# Step 1: SHIFT
parser.parse_step("S")
print("\nAfter SHIFT:")
print("Stack:", parser.stack)
print("Buffer:", parser.buffer)
print("Dependencies:", parser.dependencies)

# Step 2: SHIFT
parser.parse_step("S")
print("\nAfter SHIFT:")
print("Stack:", parser.stack)
print("Buffer:", parser.buffer)
print("Dependencies:", parser.dependencies)

# Step 3: LEFT-ARC
parser.parse_step("LA")
print("\nAfter LEFT-ARC:")
print("Stack:", parser.stack)
print("Buffer:", parser.buffer)
print("Dependencies:", parser.dependencies)

# Step 4: RIGHT-ARC
parser.parse_step("RA")
print("\nAfter RIGHT-ARC:")
print("Stack:", parser.stack)
print("Buffer:", parser.buffer)
print("Dependencies:", parser.dependencies)
