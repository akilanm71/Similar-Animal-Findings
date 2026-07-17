import numpy as np

from sklearn.decomposition import PCA


class VisualizationService:

    def reduce_dimension(self,embeddings,):

        embeddings = np.array(embeddings)

        pca = PCA(n_components=2,random_state=42,)

        reduced = pca.fit_transform(embeddings)

        return reduced