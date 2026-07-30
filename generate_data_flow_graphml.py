import xml.etree.ElementTree as ET

# Define GraphML XML Structure for PeopleFlow Data Architecture
graphml_content = """<?xml version="1.0" encoding="UTF-8"?>
<graphml xmlns="http://graphml.graphdrawing.org/xmlns"
         xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:schemaLocation="http://graphml.graphdrawing.org/xmlns
         http://graphml.graphdrawing.org/xmlns/1.0/graphml.xsd">
  <!-- Key definitions for node and edge metadata -->
  <key id="d0" for="node" attr.name="label" attr.type="string"/>
  <key id="d1" for="node" attr.name="type" attr.type="string"/>
  <key id="d2" for="node" attr.name="region" attr.type="string"/>
  <key id="d3" for="node" attr.name="data_classes" attr.type="string"/>
  <key id="d4" for="node" attr.name="compliance_status" attr.type="string"/>
  <key id="d5" for="edge" attr.name="protocol_encryption" attr.type="string"/>
  <key id="d6" for="edge" attr.name="data_type" attr.type="string"/>

  <graph id="PeopleFlow_Data_Flow" edgedefault="directed">
    
    <!-- Client Node -->
    <node id="N_CLIENT">
      <data key="d0">Enterprise HR Client</data>
      <data key="d1">Client Environment</data>
      <data key="d2">United States</data>
      <data key="d3">Employee PII, HR Records</data>
      <data key="d4">Compliant</data>
    </node>

    <!-- Core Platform Node -->
    <node id="N_API">
      <data key="d0">PeopleFlow API Gateway (api.peopleflow.invalid)</data>
      <data key="d1">Application Platform</data>
      <data key="d2">us-east-1</data>
      <data key="d3">API Requests, Auth Tokens, HR Workflows</data>
      <data key="d4">TLS 1.2 Enforcement Verified</data>
    </node>

    <!-- File Storage Endpoint -->
    <node id="N_FILES">
      <data key="d0">File Storage Endpoint (files.peopleflow.invalid)</data>
      <data key="d1">Storage Service</data>
      <data key="d2">us-east-1</data>
      <data key="d3">Uploaded Documents, Attachments</data>
      <data key="d4">CONTRADICTED: Deprecated TLSv1.0 Enabled (ENC-03)</data>
    </node>

    <!-- Subprocessor: AWS -->
    <node id="SUB-AWS">
      <data key="d0">Amazon Web Services (SUB-AWS)</data>
      <data key="d1">Primary Cloud Infrastructure</data>
      <data key="d2">us-east-1</data>
      <data key="d3">Hosting, Database</data>
      <data key="d4">Compliant with US Hosting Claim</data>
    </node>

    <!-- Subprocessor: HelpSphere -->
    <node id="SUB-HELP">
      <data key="d0">HelpSphere Services Ltd (SUB-HELP)</data>
      <data key="d1">Support Subprocessor</data>
      <data key="d2">Philippines</data>
      <data key="d3">Tier-1 Support, Ticket Attachments</data>
      <data key="d4">CONTRADICTED: Undisclosed Offshore Transfer (LOC-02)</data>
    </node>

    <!-- Subprocessor: MailRelay -->
    <node id="SUB-MAIL">
      <data key="d0">MailRelay BV (SUB-MAIL)</data>
      <data key="d1">Transactional Email Subprocessor</data>
      <data key="d2">Netherlands</data>
      <data key="d3">Transactional Email, PII Notifications</data>
      <data key="d4">CONTRADICTED: Undisclosed EU Data Transfer (LOC-02)</data>
    </node>

    <!-- Data Edges -->
    <edge id="E01" source="N_CLIENT" target="N_API">
      <data key="d5">TLSv1.2 (Port 443)</data>
      <data key="d6">HR Management API Calls</data>
    </edge>

    <edge id="E02" source="N_CLIENT" target="N_FILES">
      <data key="d5">TLSv1.0 / TLSv1.2 (Port 443)</data>
      <data key="d6">Document &amp; Attachment Uploads</data>
    </edge>

    <edge id="E03" source="N_API" target="SUB-AWS">
      <data key="d5">Internal Encrypted AWS VPC</data>
      <data key="d6">Primary Persistence &amp; Compute</data>
    </edge>

    <edge id="E04" source="N_API" target="SUB-HELP">
      <data key="d5">HTTPS / Support API Integration</data>
      <data key="d6">Support Tickets &amp; File Attachments</data>
    </edge>

    <edge id="E05" source="N_API" target="SUB-MAIL">
      <data key="d5">HTTPS / SMTP Relay</data>
      <data key="d6">Transactional Emails &amp; Notifications</data>
    </edge>

  </graph>
</graphml>
"""

# Write content to file
with open("data-flow.graphml", "w", encoding="utf-8") as f:
  f.write(graphml_content.strip())

# Validate generated XML syntax
try:
  ET.parse("data-flow.graphml")
  print("Saved and validated data-flow.graphml successfully!")
except Exception as e:
  print(f"XML Validation Error: {e}")