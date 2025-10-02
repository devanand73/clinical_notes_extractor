
import streamlit as st
import langextract as lx
import pandas as pd
import textwrap
import os
import json
from typing import List, Dict, Any
import time

# Page configuration
st.set_page_config(
    page_title="Clinical Notes Extractor",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for medical app styling
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stApp {
        max-width: 1400px;
        margin: 0 auto;
    }
    h1 {
        color: #1e3a8a;
        font-weight: 600;
    }
    h2, h3 {
        color: #2563eb;
    }
    .stAlert {
        border-radius: 10px;
    }
    .extraction-card {
        background: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin: 10px 0;
    }
    </style>
    """, unsafe_allow_html=True)

# Default few-shot examples for clinical notes
DEFAULT_EXAMPLES = [
    {
        "text": "Patient was prescribed Lisinopril 10mg PO once daily for hypertension. After 3 days, developed a persistent dry cough and discontinued medication.",
        "extractions": [
            {"class": "medication", "text": "Lisinopril", "attributes": {"indication": "hypertension"}},
            {"class": "dosage", "text": "10mg", "attributes": {}},
            {"class": "route", "text": "PO", "attributes": {}},
            {"class": "frequency", "text": "once daily", "attributes": {}},
            {"class": "duration", "text": "3 days", "attributes": {}},
            {"class": "adverse_reaction", "text": "persistent dry cough", "attributes": {"severity": "moderate", "action": "discontinued"}}
        ]
    },
    {
        "text": "Started on Metformin 500mg orally BID with meals. Experienced mild nausea during first week but continued treatment. Duration planned for ongoing.",
        "extractions": [
            {"class": "medication", "text": "Metformin", "attributes": {}},
            {"class": "dosage", "text": "500mg", "attributes": {}},
            {"class": "route", "text": "orally", "attributes": {}},
            {"class": "frequency", "text": "BID with meals", "attributes": {}},
            {"class": "adverse_reaction", "text": "mild nausea", "attributes": {"severity": "mild", "action": "continued"}},
            {"class": "duration", "text": "first week", "attributes": {}},
        ]
    },
    {
        "text": "Administered Morphine 4mg IV q4h PRN for postoperative pain. No adverse effects reported. Treatment continued for 48 hours.",
        "extractions": [
            {"class": "medication", "text": "Morphine", "attributes": {"indication": "postoperative pain"}},
            {"class": "dosage", "text": "4mg", "attributes": {}},
            {"class": "route", "text": "IV", "attributes": {}},
            {"class": "frequency", "text": "q4h PRN", "attributes": {}},
            {"class": "duration", "text": "48 hours", "attributes": {}},
        ]
    }
]

def convert_examples_to_langextract_format(examples: List[Dict]) -> List[lx.data.ExampleData]:
    """Convert JSON examples to LangExtract ExampleData format"""
    langextract_examples = []
    
    for example in examples:
        extractions = []
        example_extractions = example.get("extractions", []) if example else []
        for ext in (example_extractions or []):
            extractions.append(
                lx.data.Extraction(
                    extraction_class=ext.get("class", "") if ext else "",
                    extraction_text=ext.get("text", "") if ext else "",
                    attributes=ext.get("attributes", {}) if ext else {}
                )
            )
        
        langextract_examples.append(
            lx.data.ExampleData(
                text=example.get("text", "") if example else "",
                extractions=extractions
            )
        )
    
    return langextract_examples

def extract_clinical_entities(
    text: str,
    model_type: str,
    api_key: str = None,
    model_name: str = None,
    custom_examples: List[Dict] = None
) -> Dict[str, Any]:
    """Extract clinical entities using LangExtract"""
    
    # Define extraction prompt
    prompt = textwrap.dedent("""\
        Extract medication information and adverse drug reactions from clinical notes.
        Use exact text for extractions. Do not paraphrase or create overlapping entities.
        Extract the following entity types:
        - medication: Drug names
        - dosage: Amount of medication (e.g., 10mg, 500mg)
        - route: Administration route (e.g., PO, IV, orally, subcutaneous)
        - frequency: How often medication is taken (e.g., BID, TID, q4h, once daily)
        - adverse_reaction: Any adverse effects or side effects experienced
        - duration: How long medication was/will be taken
        
        Provide meaningful attributes to add context where available (e.g., severity, action taken, indication).""")
    
    # Use custom examples if provided, otherwise use defaults
    examples_to_use = custom_examples if custom_examples else DEFAULT_EXAMPLES
    langextract_examples = convert_examples_to_langextract_format(examples_to_use)
    
    try:
        # Configure based on model type
        if model_type == "Gemini Flash":
            if not api_key:
                raise ValueError("API key is required for Gemini Flash model")
            
            result = lx.extract(
                text_or_documents=text,
                prompt_description=prompt,
                examples=langextract_examples,
                model_id="gemini-2.0-flash-exp",
                api_key=api_key
            )
        else:  # Ollama
            if not model_name:
                raise ValueError("Model name is required for Ollama")
            
            result = lx.extract(
                text_or_documents=text,
                prompt_description=prompt,
                examples=langextract_examples,
                model_id=model_name,
                model_url="http://localhost:11434",
                fence_output=False,
                use_schema_constraints=False
            )
        
        return {"success": True, "result": result}
    
    except Exception as e:
        return {"success": False, "error": str(e)}

def display_extractions_as_table(result):
    """Display extracted entities as a formatted table"""
    
    if not result or not hasattr(result, 'annotated_documents'):
        st.warning("No extractions found in the result.")
        return
    
    # Collect all extractions
    all_extractions = []
    
    annotated_docs = result.annotated_documents if result and hasattr(result, 'annotated_documents') else []
    for doc in (annotated_docs or []):
        doc_extractions = doc.extractions if doc and hasattr(doc, 'extractions') else []
        for extraction in (doc_extractions or []):
            extraction_dict = {
                "Entity Type": extraction.extraction_class if extraction and hasattr(extraction, 'extraction_class') else "N/A",
                "Extracted Text": extraction.extraction_text if extraction and hasattr(extraction, 'extraction_text') else "N/A",
                "Start Position": extraction.char_start if extraction and hasattr(extraction, 'char_start') else "N/A",
                "End Position": extraction.char_end if extraction and hasattr(extraction, 'char_end') else "N/A",
            }
            
            # Add attributes if they exist
            if extraction and hasattr(extraction, 'attributes') and extraction.attributes:
                for key, value in (extraction.attributes or {}).items():
                    extraction_dict[f"Attribute: {key}"] = value if value else "N/A"
            
            all_extractions.append(extraction_dict)
    
    if all_extractions:
        df = pd.DataFrame(all_extractions)
        st.dataframe(df, use_container_width=True, hide_index=True)
        
        # Summary statistics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Extractions", len(all_extractions))
        with col2:
            entity_types = [ext.get("Entity Type", "N/A") for ext in all_extractions]
            st.metric("Unique Entity Types", len(set(entity_types)))
        with col3:
            medication_count = sum(1 for ext in all_extractions if ext.get("Entity Type") == "medication")
            st.metric("Medications Found", medication_count)
        
        # Download option
        csv = df.to_csv(index=False)
        st.download_button(
            label="📥 Download Results as CSV",
            data=csv,
            file_name="clinical_extractions.csv",
            mime="text/csv",
        )
    else:
        st.info("No entities were extracted from the clinical note.")

# Main App
def main():
    # Header
    st.title("🏥 Clinical Notes Information Extractor")
    st.markdown("""
    Extract structured information from clinical notes using AI-powered language models.
    Identify medications, dosages, routes, frequencies, adverse reactions, and treatment duration.
    """)
    
    # Sidebar Configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # Model Selection
        model_type = st.selectbox(
            "Select Model",
            ["Gemini Flash", "Ollama (Local)"],
            help="Choose between cloud-based Gemini or local Ollama models"
        )
        
        # API Configuration
        api_key = None
        model_name = None
        
        if model_type == "Gemini Flash":
            st.subheader("🔑 Gemini API Key")
            api_key = st.text_input(
                "Enter your Gemini API Key",
                type="password",
                help="Get your API key from Google AI Studio: https://makersuite.google.com/app/apikey"
            )
            if not api_key:
                st.warning("⚠️ API key required for Gemini Flash")
        else:
            st.subheader("🖥️ Ollama Configuration")
            model_name = st.text_input(
                "Enter Ollama Model Name",
                value="llama3.2",
                help="Specify the Ollama model to use (e.g., llama3.2, mistral, gemma2)"
            )
            st.info("💡 Make sure Ollama is running locally on port 11434")
        
        st.divider()
        
        # Custom Examples Section
        st.subheader("📝 Few-Shot Examples")
        use_custom_examples = st.checkbox("Add Custom Examples", value=False)
        
        custom_examples = None
        if use_custom_examples:
            st.markdown("**Add your own few-shot examples in JSON format:**")
            example_template = json.dumps([{
                "text": "Your example clinical note here",
                "extractions": [
                    {
                        "class": "medication",
                        "text": "Drug name",
                        "attributes": {"indication": "condition"}
                    }
                ]
            }], indent=2)
            
            custom_examples_text = st.text_area(
                "Custom Examples (JSON)",
                value=example_template,
                height=200,
                help="Provide examples in JSON format to guide the extraction"
            )
            
            try:
                custom_examples = json.loads(custom_examples_text)
                st.success(f"✅ {len(custom_examples)} custom example(s) loaded")
            except json.JSONDecodeError as e:
                st.error(f"❌ Invalid JSON format: {str(e)}")
                custom_examples = None
        else:
            st.info(f"Using {len(DEFAULT_EXAMPLES)} default examples")
        
        st.divider()
        
        # About Section
        with st.expander("ℹ️ About This App"):
            st.markdown("""
            **Clinical Notes Extractor** uses Google's LangExtract library to identify and structure:
            - 💊 Medications
            - 📊 Dosages
            - 💉 Administration routes
            - ⏰ Frequencies
            - ⚠️ Adverse reactions
            - 📅 Treatment duration
            
            **Privacy Notice**: Clinical data should be de-identified before processing.
            This is a demonstration tool and not intended for production medical use.
            """)
    
    # Main Content Area
    st.header("📄 Input Clinical Note")
    
    # Input method selection
    input_method = st.radio(
        "Select Input Method",
        ["Text Input", "File Upload"],
        horizontal=True
    )
    
    clinical_text = None
    
    if input_method == "Text Input":
        clinical_text = st.text_area(
            "Enter or paste clinical note:",
            height=200,
            placeholder="Example: Patient was prescribed Metformin 500mg PO BID for diabetes management. After one week, experienced mild gastrointestinal upset but continued treatment...",
            help="Enter the clinical note text you want to extract information from"
        )
    else:
        uploaded_file = st.file_uploader(
            "Upload clinical note (.txt file)",
            type=["txt"],
            help="Upload a text file containing the clinical note"
        )
        
        if uploaded_file is not None:
            try:
                clinical_text = uploaded_file.read().decode("utf-8")
                st.success(f"✅ File uploaded: {uploaded_file.name}")
                with st.expander("Preview uploaded text"):
                    st.text(clinical_text[:500] + ("..." if len(clinical_text) > 500 else ""))
            except Exception as e:
                st.error(f"❌ Error reading file: {str(e)}")
    
    # Extract Button
    if st.button("🔍 Extract Clinical Information", type="primary", use_container_width=True):
        if not clinical_text or not clinical_text.strip():
            st.error("⚠️ Please provide clinical note text to extract.")
            return
        
        if model_type == "Gemini Flash" and not api_key:
            st.error("⚠️ Please enter your Gemini API key in the sidebar.")
            return
        
        if model_type == "Ollama (Local)" and not model_name:
            st.error("⚠️ Please enter the Ollama model name in the sidebar.")
            return
        
        # Show processing status
        with st.status("🔄 Processing clinical note...", expanded=True) as status:
            st.write("📝 Preparing extraction prompt...")
            time.sleep(0.5)
            
            st.write("🤖 Initializing language model...")
            time.sleep(0.5)
            
            st.write("🔍 Extracting clinical entities...")
            
            # Perform extraction
            result = extract_clinical_entities(
                text=clinical_text,
                model_type=model_type,
                api_key=api_key,
                model_name=model_name,
                custom_examples=custom_examples
            )
            
            if result and result.get("success"):
                st.write("✅ Extraction complete!")
                status.update(label="✅ Extraction completed successfully!", state="complete", expanded=False)
            else:
                error_msg = result.get('error', 'Unknown error') if result else 'Unknown error'
                st.write(f"❌ Extraction failed: {error_msg}")
                status.update(label="❌ Extraction failed", state="error", expanded=False)
        
        # Display results
        if result and result.get("success"):
            st.header("📊 Extracted Clinical Information")
            
            st.markdown("### 📋 Structured Data")
            display_extractions_as_table(result.get("result"))
            
            # Display raw result in expander
            with st.expander("🔧 View Raw Extraction Result"):
                extraction_result = result.get("result")
                annotated_docs_count = len(extraction_result.annotated_documents) if extraction_result and hasattr(extraction_result, 'annotated_documents') else 0
                st.json({
                    "total_documents": annotated_docs_count,
                    "model_used": model_type,
                    "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
                })
        else:
            error_msg = result.get('error', 'Unknown error') if result else 'Unknown error'
            st.error(f"""
            ### ❌ Extraction Failed
            
            **Error:** {error_msg}
            
            **Troubleshooting:**
            - Verify your API key or model configuration
            - Check that Ollama is running (for local models)
            - Ensure the clinical note text is not empty
            - Try with a different model or simpler text
            """)

if __name__ == "__main__":
    main()
