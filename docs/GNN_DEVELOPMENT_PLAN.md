
# AtmoGraph – GNN Development Plan

## 1. Overview

Week 3 of AtmoGraph focuses on Graph Neural Network (GNN) prediction.

The objective is to analyse supply-chain graph data and estimate how disruptions can affect connected companies.

## 2. Planned Development Tasks

### 2.1 Feature Engineering
Prepare relevant features from supply-chain data for graph-based learning.

### 2.2 Graph Dataset Preparation
Convert the existing supply-chain graph into a format suitable for GNN development.

### 2.3 GNN Architecture
Design and develop a Graph Neural Network model for supply-chain analysis.

### 2.4 Model Training
Train the model using historical disruption information.

### 2.5 Delay Prediction
Estimate potential downstream shipping delays for connected companies.

### 2.6 Model Evaluation
Compare model predictions with the available ground-truth disruption scenarios.

### 2.7 Risk Visualization
Highlight companies that may be affected by supply-chain disruptions.

## 3. Expected Outcome

The expected outcome is a system that estimates which connected companies could experience downstream delays when a disruption occurs.

## 4. Evaluation

The model should be evaluated against the 30 available disruption scenarios rather than assuming prediction accuracy.

## 5. Conclusion

GNN development is an important next phase of AtmoGraph. It aims to improve supply-chain disruption analysis by learning patterns from interconnected graph data.
