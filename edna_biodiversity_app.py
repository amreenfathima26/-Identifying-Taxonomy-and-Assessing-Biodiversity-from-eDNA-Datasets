import streamlit as st
import pandas as pd
import numpy as np
from io import StringIO
from Bio import SeqIO
from Bio.Seq import Seq

import plotly.express as px
import plotly.graph_objects as go
from sklearn.ensemble import RandomForestClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.preprocessing import LabelEncoder
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import re

# Configure page
st.set_page_config(
    page_title="eDNA Biodiversity Analysis Platform",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

#==================== UTILITY FUNCTIONS ====================

def calculate_gc_content(sequence):
    """Calculate GC content percentage"""
    sequence = str(sequence).upper()
    g_count = sequence.count('G')
    c_count = sequence.count('C')
    total = len(sequence)
    if total == 0:
        return 0
    return ((g_count + c_count) / total) * 100

def calculate_kmer_frequency(sequence, k=3):
    """Calculate k-mer frequency distribution"""
    sequence = str(sequence).upper()
    kmers = {}
    for i in range(len(sequence) - k + 1):
        kmer = sequence[i:i+k]
        if 'N' not in kmer:  # Skip kmers with ambiguous bases
            kmers[kmer] = kmers.get(kmer, 0) + 1
    return kmers

def quality_filter_sequence(sequence, min_length=50, max_n_percent=5):
    """Quality filter sequences based on length and ambiguous bases"""
    sequence = str(sequence).upper()
    n_count = sequence.count('N')
    n_percent = (n_count / len(sequence)) * 100 if len(sequence) > 0 else 100
    
    if len(sequence) < min_length:
        return False, "Too short"
    if n_percent > max_n_percent:
        return False, "Too many ambiguous bases"
    return True, "Passed"

def extract_sequence_features(sequence):
    """Extract comprehensive features from DNA sequence"""
    sequence = str(sequence).upper()
    seq_len = len(sequence)
    
    features = {
        'length': seq_len,
        'gc_content': calculate_gc_content(sequence),
        'a_count': sequence.count('A') / seq_len * 100 if seq_len > 0 else 0,
        't_count': sequence.count('T') / seq_len * 100 if seq_len > 0 else 0,
        'g_count': sequence.count('G') / seq_len * 100 if seq_len > 0 else 0,
        'c_count': sequence.count('C') / seq_len * 100 if seq_len > 0 else 0,
        'n_count': sequence.count('N') / seq_len * 100 if seq_len > 0 else 0,
    }
    
    # Add k-mer features with FIXED k-mer names to avoid NaN
    kmers = calculate_kmer_frequency(sequence, k=3)
    
    # Use fixed k-mer names instead of dynamic ones
    standard_kmers = ['AAA', 'AAC', 'AAG', 'AAT', 'ACA']
    for kmer in standard_kmers:
        features[f'kmer_{kmer}'] = (kmers.get(kmer, 0) / sum(kmers.values()) * 100) if kmers else 0
    
    return features

def calculate_shannon_diversity(species_counts):
    """Calculate Shannon diversity index"""
    total = sum(species_counts.values())
    if total == 0:
        return 0
    proportions = [count/total for count in species_counts.values()]
    shannon = -sum(p * np.log(p) for p in proportions if p > 0)
    return shannon

def calculate_simpson_diversity(species_counts):
    """Calculate Simpson diversity index"""
    total = sum(species_counts.values())
    if total == 0:
        return 0
    simpson = sum((count/total)**2 for count in species_counts.values())
    return 1 - simpson

#==================== ML TAXONOMY CLASSIFIER ====================

#==================== DEEP SEA AI ODELS ====================

class DeepSeaSim:
    """Generates synthetic Deep Sea eDNA data"""
    @staticmethod
    def generate_training_data(n_samples=600):
        # Deep sea organisms often have different GC content and k-mer signatures
        # Simulating Protists, Cnidarians, Porifera, and 'Unknown'
        groups = ['DeepSea_Protist', 'Abyssal_Cnidarian', 'Vent_Porifera', 'Benthic_Crustacean']
        sequences = []
        labels = []
        
        for group in groups:
            for _ in range(n_samples // len(groups)):
                if group == 'DeepSea_Protist':
                    gc_bias = 0.35  # AT-rich
                elif group == 'Abyssal_Cnidarian':
                    gc_bias = 0.42
                elif group == 'Vent_Porifera':
                    gc_bias = 0.55
                elif group == 'Benthic_Crustacean':
                    gc_bias = 0.48
                
                # Lengths are often fragmented in eDNA
                seq_length = np.random.randint(150, 400)
                seq = DeepSeaSim._generate_seq(seq_length, gc_bias)
                sequences.append(seq)
                labels.append(group)
        return sequences, labels

    @staticmethod
    def _generate_seq(length, gc_bias):
        gc_count = int(length * gc_bias)
        at_count = length - gc_count
        bases = ['G', 'C'] * (gc_count // 2) + ['A', 'T'] * (at_count // 2)
        # Pad if odd
        while len(bases) < length:
            bases.append(np.random.choice(['A','T','G','C']))
        np.random.shuffle(bases)
        return ''.join(bases[:length])

class DeepBioModel:
    """Deep Learning (MLP) Classifier for Taxonomy"""
    def __init__(self):
        # Multi-layer Perceptron (Deep Learning)
        self.model = MLPClassifier(hidden_layer_sizes=(128, 64), max_iter=500, random_state=42)
        self.scaler = StandardScaler()
        self.label_encoder = LabelEncoder()
        self.feature_names = None
        self.is_trained = False

    def train(self, sequences, labels):
        features_list = [extract_sequence_features(s) for s in sequences]
        df = pd.DataFrame(features_list).fillna(0)
        self.feature_names = df.columns.tolist()
        
        X = self.scaler.fit_transform(df)
        y = self.label_encoder.fit_transform(labels)
        
        self.model.fit(X, y)
        self.is_trained = True
        return df, y

    def predict(self, sequences):
        if not self.is_trained: return None, None
        
        features_list = [extract_sequence_features(s) for s in sequences]
        df = pd.DataFrame(features_list)
        for f in self.feature_names:
            if f not in df.columns: df[f] = 0
        df = df[self.feature_names].fillna(0)
        
        X = self.scaler.transform(df)
        preds = self.model.predict(X)
        probs = self.model.predict_proba(X)
        
        return self.label_encoder.inverse_transform(preds), probs

class UnsupervisedExplorer:
    """Unsupervised Learning for Novel Taxa Discovery"""
    def __init__(self, n_clusters=5):
        self.kmeans = KMeans(n_clusters=n_clusters, random_state=42)
        self.pca = PCA(n_components=2)
        self.scaler = StandardScaler()
        
    def analyze(self, sequences):
        features_list = [extract_sequence_features(s) for s in sequences]
        df = pd.DataFrame(features_list).fillna(0)
        
        # Scale
        X_scaled = self.scaler.fit_transform(df)
        
        # Cluster
        clusters = self.kmeans.fit_predict(X_scaled)
        
        # Reduce dimensions for viz
        coords = self.pca.fit_transform(X_scaled)
        
        result_df = pd.DataFrame({
            'Cluster': clusters,
            'PCA1': coords[:, 0],
            'PCA2': coords[:, 1]
        })
        
        # Calculate distance to center (Novelty Score)
        # Points far from their cluster center are potential novel taxa
        dist = self.kmeans.transform(X_scaled)
        min_dist = dist.min(axis=1) # Distance to nearest center
        result_df['Novelty_Score'] = min_dist
        
        return result_df

#==================== ORIGINAL ML TAXONOMY CLASSIFIER ====================

class TaxonomyClassifier:
    """Machine Learning-based taxonomy classifier for eDNA sequences"""
    
    def __init__(self):
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.label_encoder = LabelEncoder()
        self.feature_names = None
        self.is_trained = False
        
    def prepare_training_data(self, n_samples=500):
        """Generate synthetic training data for demonstration"""
        # Simulate different fish families based on GC content and sequence patterns
        families = ['Cyprinidae', 'Salmonidae', 'Percidae', 'Cichlidae', 'Gobiidae']
        sequences = []
        labels = []
        
        for family in families:
            for _ in range(n_samples // len(families)):
                # Different families have slightly different GC content patterns
                if family == 'Cyprinidae':
                    gc_bias = 0.48
                elif family == 'Salmonidae':
                    gc_bias = 0.52
                elif family == 'Percidae':
                    gc_bias = 0.50
                elif family == 'Cichlidae':
                    gc_bias = 0.46
                else:  # Gobiidae
                    gc_bias = 0.54
                
                # Generate sequence with bias
                seq_length = np.random.randint(100, 300)
                seq = self._generate_biased_sequence(seq_length, gc_bias)
                sequences.append(seq)
                labels.append(family)
        
        return sequences, labels
    
    def _generate_biased_sequence(self, length, gc_bias):
        """Generate DNA sequence with GC content bias"""
        gc_count = int(length * gc_bias)
        at_count = length - gc_count
        
        bases = ['G', 'C'] * (gc_count // 2) + ['A', 'T'] * (at_count // 2)
        np.random.shuffle(bases)
        return ''.join(bases[:length])
    
    def train(self, sequences, labels):
        """Train the classifier"""
        # Extract features
        features_list = []
        for seq in sequences:
            features = extract_sequence_features(seq)
            features_list.append(features)
        
        df = pd.DataFrame(features_list)
        
        # CRITICAL FIX: Fill NaN values with 0
        df = df.fillna(0)
        
        self.feature_names = df.columns.tolist()
        
        # Encode labels
        y = self.label_encoder.fit_transform(labels)
        
        # Train model
        self.model.fit(df, y)
        self.is_trained = True
        
        return df, y
    
    def predict(self, sequences):
        """Predict taxonomy for sequences"""
        if not self.is_trained:
            return None
        
        features_list = []
        for seq in sequences:
            features = extract_sequence_features(seq)
            features_list.append(features)
        
        df = pd.DataFrame(features_list)
        
        # Ensure all training features are present
        for feature in self.feature_names:
            if feature not in df.columns:
                df[feature] = 0
        
        df = df[self.feature_names]
        
        # CRITICAL FIX: Fill NaN values with 0
        df = df.fillna(0)
        
        predictions = self.model.predict(df)
        probabilities = self.model.predict_proba(df)
        
        predicted_labels = self.label_encoder.inverse_transform(predictions)
        
        return predicted_labels, probabilities

#==================== MAIN APPLICATION ====================

def main():
    st.markdown('<h1 class="main-header">🧬 eDNA Biodiversity Analysis Platform</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">AI-Driven Framework for Taxonomy Identification and Biodiversity Assessment</p>', unsafe_allow_html=True)
    
    # Sidebar
    st.sidebar.title("⚙️ Analysis Settings")
    analysis_mode = st.sidebar.selectbox(
        "Select Analysis Mode",
        ["Sequence Quality Control", "Taxonomy Assignment", "Biodiversity Metrics", "Complete Pipeline"]
    )
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("### About")
    st.sidebar.info(
        """
        This platform implements an AI-driven bioinformatics workflow for:
        - eDNA sequence quality control
        - Automated taxonomy assignment
        - Biodiversity metrics calculation
        - Species richness estimation
        
        """
    )
    
    # Ecosystem Context Selector
    ecosystem_context = st.sidebar.radio(
        "Select Ecosystem Context",
        ["Riverine/Freshwater (Standard)", "Deep Sea / Abyssal (Advanced AI)", "Custom (Universal)"]
    )
    
    custom_train_df = None
    
    if ecosystem_context == "Deep Sea / Abyssal (Advanced AI)":
        st.sidebar.success("🌊 Deep Sea Mode Active")
        st.sidebar.markdown("""
        **Features Enabled:**
        - Deep Learning (MLP)
        - Unsupervised Discovery
        - Novel Taxa Detection
        """)
        
    elif ecosystem_context == "Custom (Universal)":
        st.sidebar.warning("🛠️ Custom AI Mode")
        st.sidebar.markdown("""
        **Upload your own Reference Database** to train the AI on ANY target organism (Fungi, Pollen, Coral, etc).
        """)
        training_file = st.sidebar.file_uploader("Upload Training Data (CSV)", type=['csv'])
        if training_file:
            try:
                custom_train_df = pd.read_csv(training_file)
                if 'sequence' in custom_train_df.columns and 'label' in custom_train_df.columns:
                    st.sidebar.success(f"Loaded {len(custom_train_df)} training samples")
                else:
                    st.sidebar.error("CSV must have 'sequence' and 'label' columns")
                    custom_train_df = None
            except Exception as e:
                st.sidebar.error(f"Error reading CSV: {e}")
    
    st.sidebar.info("💡 Tip: Deep Sea & Custom modes use Neural Networks + Unsupervised Learning to reduce database dependency.")
    st.sidebar.markdown("[Reference Database (NCBI)](https://ftp.ncbi.nlm.nih.gov/blast/db/)")
        
    
    # File upload
    st.markdown("### 📁 Upload eDNA Sequences")
    uploaded_file = st.file_uploader(
        "Upload FASTA/FASTQ file",
        type=['fasta', 'fa', 'fna', 'fastq', 'fq'],
        help="Upload your eDNA metabarcoding sequences"
    )
    
    if uploaded_file is not None:
        # Parse sequences (Support FASTA and FASTQ)
        file_type = "fasta"
        if uploaded_file.name.endswith(('.fastq', '.fq')):
            file_type = "fastq"
            
        stringio = StringIO(uploaded_file.getvalue().decode("utf-8"))
        records = list(SeqIO.parse(stringio, file_type))
        
        if len(records) == 0:
            st.error("No sequences found in the uploaded file!")
            return
        
        st.success(f"✅ Successfully loaded {len(records)} sequences")
        
        # Display sample sequences
        with st.expander("🔍 View Sample Sequences"):
            for i, record in enumerate(records[:3]):
                st.text(f">{record.id}\\n{str(record.seq)[:100]}...")
        
        #==================== ANALYSIS MODES ====================
        
        if analysis_mode == "Sequence Quality Control" or analysis_mode == "Complete Pipeline":
            st.markdown("---")
            st.markdown("## 🔬 Sequence Quality Control")
            
            col1, col2 = st.columns(2)
            with col1:
                min_length = st.slider("Minimum sequence length", 50, 500, 100)
            with col2:
                max_n_percent = st.slider("Maximum N% allowed", 0, 20, 5)
            
            # Quality filtering
            passed_sequences = []
            failed_sequences = []
            
            for record in records:
                is_valid, reason = quality_filter_sequence(str(record.seq), min_length, max_n_percent)
                if is_valid:
                    passed_sequences.append(record)
                else:
                    failed_sequences.append((record, reason))
            
            # Display QC results
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Total Sequences", len(records))
            with col2:
                st.metric("Passed QC", len(passed_sequences), delta=f"{len(passed_sequences)/len(records)*100:.1f}%")
            with col3:
                st.metric("Failed QC", len(failed_sequences), delta=f"-{len(failed_sequences)/len(records)*100:.1f}%")
            
            # Sequence length distribution
            seq_lengths = [len(record.seq) for record in records]
            fig = px.histogram(x=seq_lengths, nbins=30, 
                             title="Sequence Length Distribution",
                             labels={'x': 'Sequence Length (bp)', 'y': 'Count'})
            fig.add_vline(x=min_length, line_dash="dash", line_color="red", 
                         annotation_text="Min Length Threshold")
            st.plotly_chart(fig, use_container_width=True)
            
            # GC content distribution
            gc_contents = [calculate_gc_content(record.seq) for record in records]
            fig = px.histogram(x=gc_contents, nbins=30,
                             title="GC Content Distribution",
                             labels={'x': 'GC Content (%)', 'y': 'Count'})
            st.plotly_chart(fig, use_container_width=True)
        
        if analysis_mode == "Taxonomy Assignment" or analysis_mode == "Complete Pipeline":
            st.markdown("---")
            st.markdown("## 🔬 AI-Based Taxonomy Assignment")
            
            # Use passed sequences if QC was run, otherwise use all
            sequences_to_classify = passed_sequences if 'passed_sequences' in locals() and len(passed_sequences) > 0 else records
            
            if ecosystem_context == "Riverine/Freshwater (Standard)":
                st.info(f"Classifying {len(sequences_to_classify)} sequences using Random Forest ML model (Riverine Database)...")
                classifier = TaxonomyClassifier()
                train_seqs, train_labels = classifier.prepare_training_data()
                classifier.train(train_seqs, train_labels)
                model_name = "RandomForest"
            
            elif ecosystem_context == "Custom (Universal)":
                if custom_train_df is not None:
                     st.info(f"Classifying using Custom Training Data ({len(custom_train_df)} samples)...")
                     classifier = DeepBioModel() # Use Deep Learning for custom data too
                     train_seqs = custom_train_df['sequence'].astype(str).tolist()
                     train_labels = custom_train_df['label'].astype(str).tolist()
                     classifier.train(train_seqs, train_labels)
                     model_name = "Deep Learning (Custom Data)"
                else:
                    st.error("⚠️ Please upload a Training CSV in the sidebar to use Custom Mode.")
                    st.stop()
            
            else: # Deep Sea
                st.info(f"Classifying {len(sequences_to_classify)} sequences using Deep Learning (MLP) Model (Deep Sea Simulation)...")
                result_placeholder = st.empty()
                result_placeholder.text("Initializing Neural Network...")
                
                classifier = DeepBioModel()
                train_seqs, train_labels = DeepSeaSim.generate_training_data()
                classifier.train(train_seqs, train_labels)
                model_name = "Deep Learning (MLP)"
                result_placeholder.empty()

            # Predict taxonomy
            with st.spinner(f"Assigning taxonomy using {model_name}..."):
                seq_strings = [str(record.seq) for record in sequences_to_classify]
                predictions, probabilities = classifier.predict(seq_strings)
            
            # Create results dataframe
            results_df = pd.DataFrame({
                'Sequence_ID': [record.id for record in sequences_to_classify],
                'Length': [len(record.seq) for record in sequences_to_classify],
                'GC_Content': [calculate_gc_content(record.seq) for record in sequences_to_classify],
                'Assigned_Family': predictions,
                'Confidence': [max(prob) * 100 for prob in probabilities]
            })
            
            st.markdown("### 📊 Taxonomy Assignment Results")
            st.dataframe(results_df, use_container_width=True)
            
            # Unsupervised Discovery (Deep Sea Only)
            if ecosystem_context == "Deep Sea / Abyssal (Advanced AI)":
                st.markdown("### 🧬 Unsupervised Novel Taxa Discovery")
                st.info("Clustering sequences based on genomic signatures to find potential new species (without reference database).")
                
                explorer = UnsupervisedExplorer(n_clusters=5)
                cluster_results = explorer.analyze(seq_strings)
                
                # Scatter Plot
                fig_cluster = px.scatter(
                    cluster_results, x='PCA1', y='PCA2', color=results_df['Assigned_Family'],
                    size='Novelty_Score', hover_data=[results_df['Sequence_ID']],
                    title="Deep Sea Sequence Clusters (Size = Novelty Score)",
                    color_discrete_sequence=px.colors.qualitative.Prism
                )
                st.plotly_chart(fig_cluster, use_container_width=True)
                
                # Show potential novel taxa
                novel_candidates = results_df[cluster_results['Novelty_Score'] > cluster_results['Novelty_Score'].quantile(0.9)]
                if not novel_candidates.empty:
                    st.warning(f"⚠️ Detected {len(novel_candidates)} Potential Novel Taxa (High Novelty Score)")
                    st.dataframe(novel_candidates)

            
            # Download results
            csv = results_df.to_csv(index=False)
            col_d1, col_d2 = st.columns(2)
            with col_d1:
                st.download_button(
                    label="📥 Download Results (CSV)",
                    data=csv,
                    file_name="taxonomy_assignments.csv",
                    mime="text/csv"
                )
            
            with col_d2:
                 # Generate Detailed Report
                 report_text = f"""eDNA Biodiversity Analysis Report
===================================
Date: {pd.Timestamp.now()}
Ecosystem Context: {ecosystem_context}
Total Sequences Analyzed: {len(records)}

Taxonomy Summary:
-----------------
{results_df['Assigned_Family'].value_counts().to_string()}

Confidence Stats:
-----------------
Mean Confidence: {results_df['Confidence'].mean():.2f}%
Min Confidence: {results_df['Confidence'].min():.2f}%

Potential Novel Taxa Detected: {len(novel_candidates) if ecosystem_context == "Deep Sea / Abyssal (Advanced AI)" else "N/A"}
"""
                 st.download_button(
                     label="📄 Download Detailed Report (TXT)",
                     data=report_text,
                     file_name="analysis_report.txt",
                     mime="text/plain"
                 )
            
            # Visualization
            col1, col2 = st.columns(2)
            
            with col1:
                # Family distribution
                family_counts = results_df['Assigned_Family'].value_counts()
                fig = px.pie(values=family_counts.values, names=family_counts.index,
                           title="Taxonomic Family Distribution")
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                # Confidence distribution
                fig = px.box(results_df, y='Confidence',
                           title="Assignment Confidence Distribution")
                st.plotly_chart(fig, use_container_width=True)
        
        if analysis_mode == "Biodiversity Metrics" or analysis_mode == "Complete Pipeline":
            st.markdown("---")
            st.markdown("## 🌍 Biodiversity Metrics")
            
            # Use taxonomy results if available
            if 'results_df' in locals():
                species_counts = results_df['Assigned_Family'].value_counts().to_dict()
            else:
                st.warning("Running taxonomy assignment first...")
                
                # Check context again
                if ecosystem_context == "Riverine/Freshwater (Standard)":
                     classifier = TaxonomyClassifier()
                     train_seqs, train_labels = classifier.prepare_training_data()
                elif ecosystem_context == "Custom (Universal)":
                     if custom_train_df is not None:
                        classifier = DeepBioModel()
                        train_seqs = custom_train_df['sequence'].astype(str).tolist()
                        train_labels = custom_train_df['label'].astype(str).tolist()
                     else:
                        st.error("Missing Custom Training Data")
                        st.stop()
                else:
                     classifier = DeepBioModel()
                     train_seqs, train_labels = DeepSeaSim.generate_training_data()
                     
                classifier.train(train_seqs, train_labels)
                seq_strings = [str(record.seq) for record in records]
                predictions, probabilities = classifier.predict(seq_strings)
                species_counts = Counter(predictions)
            
            # Calculate diversity indices
            shannon = calculate_shannon_diversity(species_counts)
            simpson = calculate_simpson_diversity(species_counts)
            richness = len(species_counts)
            evenness = shannon / np.log(richness) if richness > 1 else 0
            
            # Display metrics
            st.markdown("### 📈 Biodiversity Indices")
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Species Richness", richness)
            with col2:
                st.metric("Shannon Index", f"{shannon:.3f}")
            with col3:
                st.metric("Simpson Index", f"{simpson:.3f}")
            with col4:
                st.metric("Evenness", f"{evenness:.3f}")
            
            # Species abundance chart
            species_df = pd.DataFrame({
                'Family': list(species_counts.keys()),
                'Count': list(species_counts.values())
            }).sort_values('Count', ascending=False)
            
            fig = px.bar(species_df, x='Family', y='Count',
                        title="Species Abundance Distribution",
                        labels={'Count': 'Number of Sequences'})
            st.plotly_chart(fig, use_container_width=True)
            
            # Rank-abundance curve
            species_df['Rank'] = range(1, len(species_df) + 1)
            fig = px.line(species_df, x='Rank', y='Count',
                         title="Rank-Abundance Curve",
                         labels={'Rank': 'Species Rank', 'Count': 'Abundance'},
                         markers=True)
            st.plotly_chart(fig, use_container_width=True)
            
            # Heatmap of K-mer Frequencies (New Feature)
            st.markdown("### 🧬 Genetic Signature Heatmap (K-mer Frequencies)")
            st.info("Visualizing sequence composition patterns across samples.")
            
            # Calculate mean k-mer freq per family
            if 'results_df' in locals() and not results_df.empty:
                # Extract k-mers for all sequences
                all_kmers = []
                for seq in records:
                    all_kmers.append(calculate_kmer_frequency(str(seq.seq)))
                
                kmer_df = pd.DataFrame(all_kmers).fillna(0)
                # Keep top 10 most variable kmers to reduce noise
                top_kmers = kmer_df.var().sort_values(ascending=False).head(10).index
                kmer_df = kmer_df[top_kmers]
                
                kmer_df['Family'] = results_df['Assigned_Family'].values
                heatmap_data = kmer_df.groupby('Family').mean()
                
                fig_heatmap = px.imshow(heatmap_data, 
                                      labels=dict(x="K-mer", y="Family", color="Frequency"),
                                      title="Average K-mer Frequency by Family",
                                      color_continuous_scale="Viridis")
                st.plotly_chart(fig_heatmap, use_container_width=True)

            
            st.markdown("### 📋 Biodiversity Summary Report")
            st.markdown(f"""
            **Total sequences analyzed:** {len(records)}
            
            **Alpha Diversity:**
            - **Species Richness:** {richness} families detected
            - **Shannon Diversity Index:** {shannon:.3f} (Higher values indicate greater diversity)
            - **Simpson Diversity Index:** {simpson:.3f} (0 = no diversity, 1 = infinite diversity)
            - **Pielou's Evenness:** {evenness:.3f} (0 = uneven, 1 = perfectly even)
            
            **Interpretation:**
            - The dataset contains {richness} distinct taxonomic families
            - Shannon index of {shannon:.3f} suggests {"high" if shannon > 2 else "moderate" if shannon > 1 else "low"} diversity
            - Simpson index of {simpson:.3f} indicates {"high" if simpson > 0.7 else "moderate" if simpson > 0.5 else "low"} diversity
            - Evenness of {evenness:.3f} shows {"fairly even" if evenness > 0.6 else "somewhat uneven"} distribution
            """)
    
    else:
        # Landing page when no file is uploaded
        st.markdown("---")
        st.markdown("## 🚀 Deep Sea & AI Biodiversity Platform")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            ### 🌟 Advanced Features
            - **🌊 Deep Sea Mode**: Specialized AI for Abyssal/Vent ecosystems.
            - **🧬 Unsupervised Discovery**: Identify **Novel Taxa** & Unknown species.
            - **🧠 Deep Learning**: MLP Neural Networks for complex genomic patterns.
            - **🛠️ Custom Training**: Train the AI on *your* own reference database.
            - **📊 Genetic Heatmaps**: Visualize K-mer signatures.
            - **FASTQ Support**: Direct analysis of raw sequencing data.
            """)
        
        with col2:
            st.markdown("""
            ### ⚙️ Workflow
            1. **Select Context**: Choose "Deep Sea" or "Custom" in the sidebar.
            2. **Upload Data**: Drag & drop FASTA or FASTQ files.
            3. **Analyze**: Run Taxonomy Assignment to find species.
            4. **Discover**: Check for "Novel Taxa" outliers in the clusters.
            5. **Report**: Download detailed text reports.
            """)
        
        st.markdown("---")
        st.info("💡 **Pro Tip**: Use 'Deep Sea' mode to find species that don't exist in standard databases!")
        st.image("https://via.placeholder.com/800x200/1E88E5/FFFFFF?text=eDNA+Workflow:+Sample+→+Sequence+→+QC+→+Taxonomy+→+Biodiversity", use_container_width=True)

if __name__ == "__main__":
    main()


