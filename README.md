
# 🏥 Clinical Notes Information Extractor

A powerful Streamlit application that leverages Google's **LangExtract** library to extract structured medical information from unstructured clinical notes using state-of-the-art Large Language Models (LLMs).

![LangExtract Workflow](Langextract_flow.jpg)

## 📋 Overview

The Clinical Notes Information Extractor transforms unstructured clinical documentation into structured, machine-readable data. Using advanced prompt engineering and few-shot learning techniques, this application identifies and extracts critical medical entities from clinical narratives, making it easier to:

- **Analyze medication patterns** across patient populations
- **Track adverse drug reactions** systematically
- **Structure clinical data** for research and analytics
- **Improve clinical documentation** quality and consistency
- **Enable data-driven healthcare** insights

### What It Does

The application processes clinical notes (physician notes, discharge summaries, medication records, etc.) and automatically identifies:

- 💊 **Medication Names**: Drug names and pharmaceutical products
- 📊 **Dosages**: Quantities and strengths (e.g., 500mg, 10ml)
- 💉 **Routes of Administration**: How medications are given (PO, IV, subcutaneous, etc.)
- ⏰ **Frequencies**: Dosing schedules (BID, TID, q4h, once daily, etc.)
- ⚠️ **Adverse Drug Reactions (ADRs)**: Side effects and complications
- 📅 **Treatment Duration**: How long medications are prescribed

### How It Works

The application uses **LangExtract**, a prompt-based extraction framework that:

1. **Accepts unstructured text** (clinical notes)
2. **Applies extraction rules** defined through natural language prompts
3. **Uses few-shot learning** with clinical examples to guide the model
4. **Produces structured output** with labeled entities and attributes
5. **Presents results** in an easy-to-read table format

This approach leverages the in-context learning capabilities of modern LLMs without requiring model fine-tuning or complex rule-based systems.

---

## ✨ Features

### Core Capabilities

- **🤖 Multiple LLM Support**: 
  - **Google Gemini Flash** (cloud-based, high performance)
  - **Ollama** (local models for privacy-sensitive data)
  
- **🎯 Comprehensive Entity Extraction**:
  - Medication names with contextual attributes (indication, brand/generic)
  - Precise dosage information
  - Administration routes (oral, intravenous, topical, etc.)
  - Dosing frequencies and schedules
  - Adverse drug reactions with severity levels
  - Treatment duration and timelines

- **📚 Few-Shot Learning**:
  - Pre-configured with 3 clinical examples
  - Support for custom examples in JSON format
  - Adaptive extraction based on provided patterns

- **📥 Flexible Input Methods**:
  - Direct text input via text area
  - File upload support (.txt files)
  - Preview uploaded content before processing

- **📊 Rich Output Visualization**:
  - Formatted data tables with all extracted entities
  - Summary statistics (total extractions, entity types, medication count)
  - Color-coded entity highlighting
  - CSV export for further analysis

- **🎨 Professional UI**:
  - Medical-themed interface design
  - Responsive layout for various screen sizes
  - Real-time processing status updates
  - Intuitive sidebar configuration

---

## 🔧 Prerequisites

Before installing the application, ensure you have:

- **Python 3.8 or higher** (Python 3.9+ recommended)
- **pip** (Python package installer)
- **Internet connection** (for Gemini Flash model or package installation)
- **4GB+ RAM** (8GB+ recommended for local Ollama models)

### Optional (for Ollama):
- **Ollama installed** on your system ([Download here](https://ollama.ai))
- **Sufficient disk space** for model downloads (2-7GB per model)

---

## 📦 Installation Instructions

### Step 1: Clone or Download the Project

If you have the project files, navigate to the project directory:

```bash
cd /home/ubuntu/clinical_notes_extractor
```

Or if downloading from a repository:

```bash
git clone <repository-url>
cd clinical_notes_extractor
```

### Step 2: Create a Virtual Environment (Recommended)

Creating a virtual environment isolates the project dependencies:

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### Step 3: Install Dependencies

Install all required Python packages using the requirements file:

```bash
pip install -r requirements.txt
```

This will install:
- **streamlit** (1.30.0): Web application framework
- **langextract** (1.0.9): Google's extraction library
- **google-generativeai** (0.8.3): Gemini API client
- **pandas** (2.1.3): Data manipulation and analysis
- **python-dotenv** (1.0.0): Environment variable management

### Step 4: Verify Installation

Check that all packages are installed correctly:

```bash
pip list | grep -E "streamlit|langextract|google-generativeai|pandas"
```

---

## ⚙️ Configuration

### Option 1: Using Gemini Flash (Cloud-Based)

#### Get Your API Key

1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click **"Get API Key"** or **"Create API Key"**
4. Copy the generated API key (starts with `AIza...`)

#### Configure in the Application

1. Start the application (see Running the Application section)
2. In the sidebar, select **"Gemini Flash"** from the model dropdown
3. Paste your API key in the **"Enter your Gemini API Key"** field
4. The key is stored only for the current session (not saved to disk)

**Benefits of Gemini Flash:**
- ✅ No local setup required
- ✅ Fast processing speed
- ✅ High accuracy
- ✅ No hardware requirements

**Considerations:**
- ⚠️ Requires internet connection
- ⚠️ Data sent to Google's servers (ensure compliance with privacy policies)
- ⚠️ API usage may incur costs (check Google's pricing)

---

### Option 2: Using Ollama (Local Models)

#### Install Ollama

1. **Download Ollama** from [ollama.ai](https://ollama.ai)
   - Linux: `curl -fsSL https://ollama.ai/install.sh | sh`
   - Mac: Download the .dmg installer
   - Windows: Download the .exe installer

2. **Verify Installation**:
   ```bash
   ollama --version
   ```

#### Pull a Model

Download a model suitable for extraction tasks:

```bash
# Recommended models:
ollama pull llama3.2        # Fast, good for general extraction
ollama pull mistral         # Balanced performance
ollama pull gemma2          # Google's open model
ollama pull llama3.1:8b     # Larger, more accurate
```

#### Start Ollama Server

Ensure Ollama is running before using the application:

```bash
ollama serve
```

This starts the Ollama server on `http://localhost:11434` (default port).

#### Configure in the Application

1. Start the application
2. In the sidebar, select **"Ollama (Local)"** from the model dropdown
3. Enter the model name (e.g., `llama3.2`, `mistral`, `gemma2`)
4. Ensure the Ollama server is running

**Benefits of Ollama:**
- ✅ Complete data privacy (everything runs locally)
- ✅ No API costs
- ✅ Works offline
- ✅ Full control over model selection

**Considerations:**
- ⚠️ Requires local installation and setup
- ⚠️ Needs sufficient RAM (8GB+ recommended)
- ⚠️ Slower processing than cloud models
- ⚠️ Model quality varies

---

### Model Selection Guide

| Model | Speed | Accuracy | Privacy | Cost | Best For |
|-------|-------|----------|---------|------|----------|
| **Gemini Flash** | ⚡⚡⚡ | ⭐⭐⭐ | Cloud | API fees | Production, high accuracy needs |
| **Ollama (llama3.2)** | ⚡⚡ | ⭐⭐ | Local | Free | Privacy-sensitive data |
| **Ollama (mistral)** | ⚡⚡ | ⭐⭐⭐ | Local | Free | Balanced performance |
| **Ollama (llama3.1:8b)** | ⚡ | ⭐⭐⭐ | Local | Free | Maximum accuracy |

---

## 🚀 Running the Application

### Start the Streamlit App

From the project directory, run:

```bash
streamlit run app.py
```

### Access the Application

The application will automatically open in your default web browser. If not, navigate to:

```
http://localhost:8501
```

**Default Port**: 8501 (Streamlit's default)

**Custom Port**: To use a different port:
```bash
streamlit run app.py --server.port 8080
```

### Stopping the Application

Press `Ctrl+C` in the terminal where Streamlit is running.

---

## 📖 Usage Instructions

### Step-by-Step Guide

#### 1. Configure Your Model

**In the Sidebar:**

- **Select Model Type**: Choose between "Gemini Flash" or "Ollama (Local)"
- **Enter Credentials**:
  - For Gemini: Paste your API key
  - For Ollama: Enter model name (e.g., `llama3.2`)

#### 2. Choose Input Method

**Two options available:**

**Option A: Text Input**
- Select **"Text Input"** radio button
- Type or paste your clinical note in the text area
- Supports multi-line text

**Option B: File Upload**
- Select **"File Upload"** radio button
- Click **"Browse files"** or drag-and-drop a `.txt` file
- Preview the uploaded content in the expander

#### 3. Configure Few-Shot Examples (Optional)

**Using Default Examples:**
- Leave **"Add Custom Examples"** unchecked
- The app uses 3 pre-configured clinical examples

**Adding Custom Examples:**
- Check **"Add Custom Examples"**
- Edit the JSON template in the text area
- Format:
  ```json
  [
    {
      "text": "Patient received Aspirin 81mg PO daily for cardioprotection.",
      "extractions": [
        {
          "class": "medication",
          "text": "Aspirin",
          "attributes": {"indication": "cardioprotection"}
        },
        {
          "class": "dosage",
          "text": "81mg",
          "attributes": {}
        },
        {
          "class": "route",
          "text": "PO",
          "attributes": {}
        },
        {
          "class": "frequency",
          "text": "daily",
          "attributes": {}
        }
      ]
    }
  ]
  ```

**Why Use Custom Examples?**
- Improve extraction accuracy for specific terminology
- Adapt to unique documentation styles
- Handle domain-specific abbreviations
- Guide attribute extraction

#### 4. Extract Information

- Click the **"🔍 Extract Clinical Information"** button
- Watch the processing status indicator
- Wait for extraction to complete (typically 5-30 seconds)

#### 5. Review Results

**Structured Data Table:**
- View all extracted entities in a formatted table
- Columns include:
  - Entity Type (medication, dosage, route, etc.)
  - Extracted Text (the actual text from the note)
  - Start/End Position (character positions in the original text)
  - Attributes (additional context like severity, indication)

**Summary Metrics:**
- Total number of extractions
- Unique entity types found
- Number of medications identified

**Download Results:**
- Click **"📥 Download Results as CSV"**
- Save the structured data for further analysis

**Raw Result View:**
- Expand **"🔧 View Raw Extraction Result"**
- See JSON representation of the extraction
- Useful for debugging or API integration

---

### Example Clinical Note

Use the provided `example_clinical_note.txt` file to test the application:

```
CLINICAL NOTE - PATIENT ENCOUNTER

Date: January 15, 2024
Patient ID: [REDACTED]
Provider: Dr. Smith

CHIEF COMPLAINT:
Patient presents with worsening hypertension despite current medication regimen.

HISTORY OF PRESENT ILLNESS:
Patient is a 58-year-old male with a history of hypertension and type 2 diabetes mellitus. 
He was started on Lisinopril 20mg PO once daily approximately 6 months ago. Blood pressure 
readings at home have been consistently elevated (150/95 mmHg). Patient also reports 
experiencing persistent dry cough for the past 3 weeks, which he attributes to seasonal allergies.

CURRENT MEDICATIONS:
1. Lisinopril 20mg orally once daily for hypertension
2. Metformin 1000mg PO BID for diabetes management
3. Atorvastatin 40mg PO at bedtime for hyperlipidemia

ASSESSMENT AND PLAN:
Given the persistent dry cough (likely ACE inhibitor-induced) and inadequate blood pressure 
control, I recommend discontinuing Lisinopril and switching to Losartan 50mg PO once daily. 
Patient tolerated Metformin well with no gastrointestinal side effects reported. Continue 
current dose. Atorvastatin to be continued as prescribed.

ADVERSE REACTIONS NOTED:
- Persistent dry cough associated with Lisinopril use (moderate severity, leading to 
  medication change)

FOLLOW-UP:
Patient to return in 4 weeks for blood pressure recheck and assessment of cough resolution.

NEW PRESCRIPTIONS:
- Losartan 50mg PO once daily (30-day supply)

DISCONTINUED MEDICATIONS:
- Lisinopril 20mg (due to adverse reaction)
```

**Expected Extractions:**
- **Medications**: Lisinopril, Metformin, Atorvastatin, Losartan
- **Dosages**: 20mg, 1000mg, 40mg, 50mg
- **Routes**: PO, orally
- **Frequencies**: once daily, BID, at bedtime
- **ADRs**: persistent dry cough
- **Durations**: 6 months, 3 weeks, 4 weeks, 30-day supply

---

## 📊 Schema Information

### Extracted Entity Types

The application extracts the following entity classes:

#### 1. **Medication** (`medication`)
- **Description**: Drug names, pharmaceutical products
- **Examples**: "Lisinopril", "Metformin", "Aspirin", "Ibuprofen"
- **Attributes**:
  - `indication`: Medical condition being treated
  - `brand_name`: Brand/trade name
  - `generic_name`: Generic drug name

#### 2. **Dosage** (`dosage`)
- **Description**: Quantity or strength of medication
- **Examples**: "500mg", "10ml", "2 tablets", "0.5mg"
- **Attributes**:
  - `unit`: Measurement unit (mg, ml, tablets)
  - `amount`: Numeric value

#### 3. **Route** (`route`)
- **Description**: Method of administration
- **Examples**: "PO" (oral), "IV" (intravenous), "subcutaneous", "topical", "IM" (intramuscular)
- **Attributes**:
  - `full_form`: Expanded abbreviation

#### 4. **Frequency** (`frequency`)
- **Description**: How often medication is taken
- **Examples**: "BID" (twice daily), "TID" (three times daily), "q4h" (every 4 hours), "once daily", "PRN" (as needed)
- **Attributes**:
  - `times_per_day`: Numeric frequency
  - `condition`: When to take (e.g., "with meals", "as needed")

#### 5. **Adverse Reaction** (`adverse_reaction`)
- **Description**: Side effects, complications, or adverse drug reactions
- **Examples**: "nausea", "dry cough", "rash", "dizziness"
- **Attributes**:
  - `severity`: mild, moderate, severe
  - `action`: Action taken (continued, discontinued, dose reduced)
  - `onset`: When the reaction occurred

#### 6. **Duration** (`duration`)
- **Description**: Length of treatment or time period
- **Examples**: "2 weeks", "6 months", "ongoing", "48 hours"
- **Attributes**:
  - `unit`: Time unit (days, weeks, months)
  - `value`: Numeric duration

### Attribute System

Attributes provide additional context for extracted entities:

```json
{
  "class": "adverse_reaction",
  "text": "persistent dry cough",
  "attributes": {
    "severity": "moderate",
    "action": "discontinued",
    "onset": "3 weeks"
  }
}
```

**Benefits of Attributes:**
- Richer semantic information
- Better data quality for analysis
- Contextual understanding of entities
- Support for complex queries

---

## 🔍 Troubleshooting

### Common Issues and Solutions

#### Issue 1: "API key required for Gemini Flash"

**Symptoms:**
- Error message when clicking extract button
- Red warning in sidebar

**Solutions:**
1. Verify you've entered an API key in the sidebar
2. Check that the API key is valid (starts with `AIza`)
3. Ensure you have API access enabled in Google AI Studio
4. Try generating a new API key

---

#### Issue 2: "Connection refused" with Ollama

**Symptoms:**
- Error message: "Connection refused to localhost:11434"
- Extraction fails immediately

**Solutions:**
1. **Start Ollama server**:
   ```bash
   ollama serve
   ```
2. **Verify Ollama is running**:
   ```bash
   curl http://localhost:11434
   ```
3. **Check if model is downloaded**:
   ```bash
   ollama list
   ```
4. **Pull the model if missing**:
   ```bash
   ollama pull llama3.2
   ```
5. **Check firewall settings** (ensure port 11434 is not blocked)

---

#### Issue 3: "No entities extracted"

**Symptoms:**
- Extraction completes but table is empty
- Message: "No entities were extracted from the clinical note"

**Solutions:**
1. **Check input text quality**:
   - Ensure text contains medical information
   - Verify text is not too short or too generic
   
2. **Try a different model**:
   - Switch between Gemini and Ollama
   - Try a larger Ollama model (e.g., `llama3.1:8b`)

3. **Add custom examples**:
   - Provide examples similar to your input text
   - Include domain-specific terminology

4. **Simplify the text**:
   - Start with a simple sentence
   - Gradually add complexity

5. **Check for special characters**:
   - Remove unusual formatting
   - Ensure text is plain text (not rich text)

---

#### Issue 4: Slow Performance

**Symptoms:**
- Extraction takes > 60 seconds
- Application becomes unresponsive

**Solutions:**
1. **For Ollama**:
   - Use a smaller model (`llama3.2` instead of `llama3.1:70b`)
   - Ensure sufficient RAM (8GB+ available)
   - Close other applications
   - Check CPU usage

2. **For Gemini**:
   - Check internet connection speed
   - Verify API rate limits haven't been exceeded
   - Try during off-peak hours

3. **Reduce input size**:
   - Process shorter text segments
   - Split large documents into chunks

---

#### Issue 5: Invalid JSON in Custom Examples

**Symptoms:**
- Error message: "Invalid JSON format"
- Red error in sidebar

**Solutions:**
1. **Validate JSON syntax**:
   - Use a JSON validator (jsonlint.com)
   - Check for missing commas, brackets, or quotes
   
2. **Use the provided template**:
   - Start with the default template
   - Modify incrementally

3. **Common JSON errors**:
   - Missing closing brackets `]` or `}`
   - Trailing commas (not allowed in JSON)
   - Unescaped quotes in text

---

#### Issue 6: Streamlit Won't Start

**Symptoms:**
- Error when running `streamlit run app.py`
- Module not found errors

**Solutions:**
1. **Verify virtual environment is activated**:
   ```bash
   which python  # Should show venv path
   ```

2. **Reinstall dependencies**:
   ```bash
   pip install -r requirements.txt --force-reinstall
   ```

3. **Check Python version**:
   ```bash
   python --version  # Should be 3.8+
   ```

4. **Try running with full path**:
   ```bash
   python -m streamlit run app.py
   ```

---

#### Issue 7: Port Already in Use

**Symptoms:**
- Error: "Address already in use"
- Can't access localhost:8501

**Solutions:**
1. **Use a different port**:
   ```bash
   streamlit run app.py --server.port 8502
   ```

2. **Kill existing Streamlit process**:
   ```bash
   # Linux/Mac:
   pkill -f streamlit
   
   # Windows:
   taskkill /F /IM streamlit.exe
   ```

3. **Find and kill process on port 8501**:
   ```bash
   # Linux/Mac:
   lsof -ti:8501 | xargs kill -9
   
   # Windows:
   netstat -ano | findstr :8501
   taskkill /PID <PID> /F
   ```

---

### Getting Help

If you encounter issues not covered here:

1. **Check the LangExtract documentation**: [GitHub](https://github.com/google/langextract)
2. **Review Streamlit docs**: [docs.streamlit.io](https://docs.streamlit.io)
3. **Check application logs** in the terminal for detailed error messages
4. **Verify all prerequisites** are met (Python version, dependencies, etc.)

---

## 🔒 Privacy and Compliance

### Important Considerations

⚠️ **CRITICAL**: This application is for **demonstration and research purposes only**.

#### Data Privacy

- **De-identify all patient data** before processing
- Remove or redact:
  - Patient names
  - Medical record numbers
  - Dates of birth
  - Social security numbers
  - Any other PHI (Protected Health Information)

#### Regulatory Compliance

- **HIPAA Compliance**: Ensure compliance with HIPAA regulations when handling patient data
- **GDPR**: Follow GDPR guidelines if processing EU patient data
- **Local Regulations**: Adhere to local healthcare data protection laws

#### Model Selection for Privacy

| Model | Data Location | Privacy Level | Recommendation |
|-------|---------------|---------------|----------------|
| **Gemini Flash** | Google Cloud | ⚠️ Cloud-based | Use only with de-identified data |
| **Ollama (Local)** | Your machine | ✅ Fully local | Preferred for sensitive data |

#### Best Practices

1. **Never use real patient data** without proper de-identification
2. **Validate all extractions manually** before clinical use
3. **Do not use for direct medical diagnosis** without physician review
4. **Maintain audit logs** of all data processing
5. **Implement access controls** in production environments
6. **Regular security audits** of the application and infrastructure

#### Disclaimer

This tool is **NOT**:
- ❌ A medical device
- ❌ FDA-approved for clinical use
- ❌ A substitute for professional medical judgment
- ❌ Guaranteed to be 100% accurate

Always have qualified healthcare professionals review and validate extracted information before making clinical decisions.

---

## 📚 References and Resources

### Official Documentation

- **LangExtract GitHub Repository**: [github.com/google/langextract](https://github.com/google/langextract)
  - Official library documentation
  - API reference
  - Additional examples

- **LangExtract README**: [LangExtract Documentation](https://github.com/google/langextract/blob/main/README.md)
  - Detailed usage guide
  - Advanced features
  - Troubleshooting tips

### Articles and Tutorials

- **"Can LangExtract Turn Messy Clinical Notes into Structured Data?"**
  - [Towards Data Science Article](https://towardsdatascience.com/can-langextract-turn-messy-clinical-notes-into-structured-data/)
  - In-depth exploration of clinical note extraction
  - Real-world use cases and examples

### Related Technologies

- **Streamlit Documentation**: [docs.streamlit.io](https://docs.streamlit.io)
  - Web app framework used for the UI
  
- **Google Gemini API**: [ai.google.dev](https://ai.google.dev)
  - Gemini model documentation
  - API pricing and limits

- **Ollama**: [ollama.ai](https://ollama.ai)
  - Local LLM platform
  - Model library and guides

### Academic Resources

- **Named Entity Recognition (NER)** in healthcare
- **Clinical Natural Language Processing** research
- **Few-shot learning** techniques
- **Prompt engineering** best practices

### Community and Support

- **LangExtract Issues**: [GitHub Issues](https://github.com/google/langextract/issues)
- **Streamlit Community**: [discuss.streamlit.io](https://discuss.streamlit.io)
- **Healthcare NLP Community**: Various forums and research groups

---

## 📄 License

This project uses the **LangExtract library** developed by Google. 

- LangExtract is released under the Apache License 2.0
- See the [LangExtract repository](https://github.com/google/langextract) for full license details

### Third-Party Licenses

This application also uses:
- **Streamlit**: Apache License 2.0
- **Pandas**: BSD 3-Clause License
- **Google Generative AI**: Google's Terms of Service

---

## 🙏 Acknowledgments

- **Google Research** for developing LangExtract
- **Streamlit** for the excellent web framework
- **Ollama** for making local LLMs accessible
- The **open-source community** for various supporting libraries

---

## 📞 Support and Contact

For questions, issues, or contributions:

1. **Application Issues**: Check the Troubleshooting section above
2. **LangExtract Issues**: [GitHub Issues](https://github.com/google/langextract/issues)
3. **Feature Requests**: Consider contributing to the project

---

## 🔄 Version History

- **v1.0.0** (Current)
  - Initial release
  - Support for Gemini Flash and Ollama models
  - Clinical entity extraction with 6 entity types
  - Few-shot learning with custom examples
  - CSV export functionality
  - Comprehensive documentation

---

**Built with ❤️ for healthcare professionals and researchers**
**useful Links**
https://www.kaggle.com/code/parulpandey/using-langextract-with-gemini
https://towardsdatascience.com/can-langextract-turn-messy-clinical-notes-into-structured-data/
https://github.com/google/langextract/tree/main

*Remember: Always prioritize patient privacy and data security when working with clinical information.*
