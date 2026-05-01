from abc import ABC, abstractmethod


class FoldModel(ABC):
	"""
	Base folding (structure prediction) model.
	"""

	@abstractmethod
	def predict(self, seq):
		"""
		Predict structure given an input sequence.

		Args:
			seq:
				Input sequence of length N.

		Returns:
			pdb_str:
				Predicted structure in a PDB format.
			pae:
				[N, N] Predicted Aligned Error matrix.
		"""
		raise NotImplemented

	def predict_batch(self, seqs):
		"""
		Predict structures for a list of sequences. Default implementation
		falls back to sequential per-sequence calls to predict; subclasses
		can override with a true batched forward pass.

		Args:
			seqs:
				List of input sequences.

		Returns:
			List of (pdb_str, pae) tuples, one per input sequence.
		"""
		return [self.predict(seq) for seq in seqs]