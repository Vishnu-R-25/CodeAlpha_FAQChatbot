from flask import Flask, render_template, request, jsonify
import difflib

app = Flask(__name__)

# FAQ Database
FAQ_DATA = {
    'what is ai': 'Artificial Intelligence (AI) is the simulation of human intelligence by machines, especially computer systems.',
    'what is machine learning': 'Machine Learning is a subset of AI where systems learn from data without being explicitly programmed.',
    'what is deep learning': 'Deep Learning uses neural networks with multiple layers to process complex data patterns.',
    'how to learn python': 'Learn Python by: 1) Start with basics, 2) Practice daily, 3) Build projects, 4) Join communities.',
    'what is neural network': 'A Neural Network is a computing system inspired by biological neural networks in animal brains.',
    'what is data science': 'Data Science combines statistics, programming, and domain knowledge to extract insights from data.',
    'how to get started with coding': 'Start with: 1) Choose a language, 2) Learn basics, 3) Practice problems, 4) Build projects.',
    'what are algorithms': 'Algorithms are step-by-step procedures for solving a problem or performing a computation.',
    'what is nlp': 'Natural Language Processing (NLP) is AI technology that helps computers understand and process human language.',
    'what is computer vision': 'Computer Vision enables machines to interpret and understand visual information from images and videos.',
    'what is tensorflow': 'TensorFlow is an open-source machine learning framework developed by Google for building neural networks.',
    'what is pytorch': 'PyTorch is a machine learning library developed by Facebook that provides flexible deep learning capabilities.',
    'what is supervised learning': 'Supervised Learning is a machine learning approach where models are trained on labeled data with known outputs.',
    'what is unsupervised learning': 'Unsupervised Learning finds hidden patterns in data without labeled examples or predefined outcomes.',
    'what is reinforcement learning': 'Reinforcement Learning trains agents to make decisions by rewarding desired behaviors and penalizing undesired ones.',
    'what is clustering': 'Clustering is an unsupervised learning technique that groups similar data points together without predefined labels.',
    'what is classification': 'Classification is a supervised learning task that assigns data points to predefined categories or classes.',
    'what is regression': 'Regression predicts continuous numerical values based on input features using statistical relationships.',
    'what is natural language understanding': 'Natural Language Understanding helps AI systems comprehend and interpret human language accurately.',
    'what is sentiment analysis': 'Sentiment Analysis determines the emotional tone or opinion expressed in text data.',
    'what is image recognition': 'Image Recognition identifies and classifies objects, people, or patterns within digital images.',
    'what is object detection': 'Object Detection locates and identifies multiple objects within an image or video frame.',
    'what is face recognition': 'Face Recognition identifies or verifies individuals by analyzing facial features in images or videos.',
    'what is predictive analytics': 'Predictive Analytics uses historical data and machine learning to forecast future events or trends.',
    'what is data preprocessing': 'Data Preprocessing cleans, transforms, and prepares raw data for machine learning models.',
    'what is feature engineering': 'Feature Engineering creates new relevant features from existing data to improve model performance.',
    'what is overfitting': 'Overfitting occurs when a model learns training data too well, performing poorly on new unseen data.',
    'what is underfitting': 'Underfitting happens when a model is too simple to capture underlying patterns in the data.',
    'what is cross validation': 'Cross Validation evaluates model performance by testing on multiple data subsets to ensure reliability.',
    'what is hyperparameter tuning': 'Hyperparameter Tuning optimizes model settings to improve learning and prediction performance.',
    'what is gradient descent': 'Gradient Descent is an optimization algorithm that minimizes loss by adjusting model parameters iteratively.',
    'what is backpropagation': 'Backpropagation calculates gradients in neural networks to update weights during training efficiently.',
    'what is activation function': 'Activation Functions introduce non-linearity in neural networks enabling them to learn complex patterns.',
    'what is convolution': 'Convolution is a mathematical operation used in CNNs to extract features from spatial data like images.',
    'what is pooling': 'Pooling reduces spatial dimensions in CNNs by selecting representative values from local regions.',
    'what is batch normalization': 'Batch Normalization accelerates training by normalizing layer inputs to have consistent distributions.',
    'what is dropout': 'Dropout randomly disables neurons during training to prevent overfitting and improve generalization.',
    'what is lstm': 'LSTM (Long Short-Term Memory) is a recurrent neural network architecture for processing sequential data.',
    'what is gru': 'GRU (Gated Recurrent Unit) is a simplified RNN variant that captures long-term dependencies efficiently.',
    'what is transformer': 'Transformers use self-attention mechanisms to process sequential data in parallel, powering modern NLP models.',
    'what is attention mechanism': 'Attention Mechanism allows models to focus on relevant parts of input data for better predictions.',
    'what is bert': 'BERT is a pre-trained transformer model by Google for understanding natural language in various tasks.',
    'what is gpt': 'GPT (Generative Pre-trained Transformer) is an autoregressive model for text generation and understanding.',
    'what is gan': 'GAN (Generative Adversarial Network) consists of generator and discriminator networks for creating synthetic data.',
    'what is autoencoder': 'Autoencoders compress data into latent representations and reconstruct it for dimensionality reduction.',
    'what is variational autoencoder': 'VAE combines autoencoders with probabilistic models to generate new data samples.',
    'what is random forest': 'Random Forest combines multiple decision trees to make more accurate and robust predictions.',
    'what is gradient boosting': 'Gradient Boosting sequentially builds trees to correct previous errors improving accuracy.',
    'what is xgboost': 'XGBoost is an optimized gradient boosting library known for high performance and accuracy.',
    'what is support vector machine': 'Support Vector Machine finds optimal hyperplanes to separate classes in classification tasks.',
    'what is naive bayes': 'Naive Bayes uses probability theory assuming feature independence for classification tasks.',
    'what is k nearest neighbors': 'K-Nearest Neighbors classifies data points based on similarity to nearby training examples.',
    'what is decision tree': 'Decision Trees make predictions by recursively splitting data based on feature conditions.',
    'what is ensemble learning': 'Ensemble Learning combines multiple models to achieve better predictions than individual models.',
    'what is bagging': 'Bagging trains multiple models on random data subsets and averages their predictions.',
    'what is boosting': 'Boosting sequentially trains models focusing on previously misclassified samples.',
    'what is stacking': 'Stacking combines multiple models using a meta-learner for improved predictions.',
    'what is transfer learning': 'Transfer Learning uses pre-trained models as starting points for new tasks saving time and resources.',
    'what is few shot learning': 'Few-Shot Learning trains models with minimal labeled examples using meta-learning techniques.',
    'what is zero shot learning': 'Zero-Shot Learning recognizes unseen classes using semantic relationships and descriptions.',
    'what is meta learning': 'Meta-Learning learns how to learn enabling models to adapt quickly with minimal data.',
    'what is federated learning': 'Federated Learning trains models across distributed devices while preserving data privacy.',
    'what is active learning': 'Active Learning selects most informative data points to label reducing annotation costs.',
    'what is semi supervised learning': 'Semi-Supervised Learning uses both labeled and unlabeled data to improve model performance.',
    'what is self supervised learning': 'Self-Supervised Learning creates labels from data itself without human annotation.',
    'what is anomaly detection': 'Anomaly Detection identifies unusual patterns or outliers in data that deviate from normal behavior.',
    'what is time series analysis': 'Time Series Analysis forecasts future values based on historical temporal patterns.',
    'what is recommendation system': 'Recommendation Systems suggest products or content based on user preferences and behavior.',
    'what is knowledge graph': 'Knowledge Graph represents relationships between entities using structured semantic networks.',
    'what is embedding': 'Embeddings represent words or data as dense vectors capturing semantic meanings.',
    'what is word2vec': 'Word2Vec converts words into dense vectors where semantically similar words are close together.',
    'what is glove': 'GloVe combines global matrix factorization with local context windows for word embeddings.',
    'what is fasttext': 'FastText extends Word2Vec by learning subword information for better word representations.',
    'what is attention is all you need': 'This landmark paper introduced Transformers using self-attention as the core mechanism.',
    'what is imagenet': 'ImageNet is a large visual database used for training and benchmarking computer vision models.',
    'what is coco dataset': 'COCO is a large-scale object detection, segmentation, and captioning dataset.',
    'what is mnist': 'MNIST is a dataset of handwritten digits commonly used for training image classification models.',
    'what is cifar': 'CIFAR contains small color images for benchmarking image classification algorithms.',
    'what is accuracy metric': 'Accuracy measures the percentage of correct predictions out of total predictions.',
    'what is precision': 'Precision measures the percentage of positive predictions that were actually correct.',
    'what is recall': 'Recall measures the percentage of actual positive cases that were correctly identified.',
    'what is f1 score': 'F1 Score is the harmonic mean of precision and recall for balanced performance evaluation.',
    'what is auc roc': 'AUC-ROC measures model performance across different classification thresholds.',
    'what is confusion matrix': 'Confusion Matrix shows true/false positives/negatives for evaluating classification models.',
    'what is loss function': 'Loss Function quantifies the difference between predicted and actual values guiding model training.',
    'what is optimization': 'Optimization adjusts model parameters to minimize loss and improve performance.',
    'what is learning rate': 'Learning Rate controls the step size when updating model parameters during training.',
    'what is batch size': 'Batch Size is the number of samples processed before updating model weights.',
    'what is epoch': 'Epoch is one complete pass through the entire training dataset.',
    'what is convergence': 'Convergence occurs when model parameters stabilize and loss stops improving significantly.',
    'what is model deployment': 'Model Deployment puts trained models into production for real-world predictions.',
    'what is inference': 'Inference uses trained models to make predictions on new unseen data.',
    'what is edge computing': 'Edge Computing runs AI models on local devices instead of centralized servers.',
    'what is distributed training': 'Distributed Training parallelizes model training across multiple machines for speed.',
    'what is quantization': 'Quantization reduces model size by representing weights with lower precision.',
    'what is pruning': 'Pruning removes unnecessary connections from models reducing size and computation.',
    'what is monitoring': 'Monitoring tracks model performance in production to detect degradation quickly.',
    'what is retraining': 'Retraining updates models with new data to maintain performance and handle data drift.',
}


def find_best_match(question):
    """Find the best matching FAQ answer"""
    question = question.lower().strip()
    
    # Get close matches
    matches = difflib.get_close_matches(question, FAQ_DATA.keys(), n=1, cutoff=0.6)
    
    if matches:
        return FAQ_DATA[matches[0]], True
    else:
        return "I don't have an answer for that. Try asking about AI, Machine Learning, Python, Data Science, etc.", False

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    try:
        data = request.json
        question = data.get('question', '').strip()
        
        if not question:
            return jsonify({'error': 'Please enter a question'}), 400
        
        answer, found = find_best_match(question)
        
        return jsonify({
            'question': question,
            'answer': answer,
            'found': found
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5001)
