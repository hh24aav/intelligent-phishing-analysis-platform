# Intelligent Phishing Analysis and Detection Platform

## System Overview

The platform is designed to analyse potentially malicious URLs, emails and websites and provide users with a risk assessment and explanation of the findings.

## Architecture

User

↓

Flask Web Application

↓

Analysis Layer

├─ URL Analysis Module

├─ Email Analysis Module

├─ Website Analysis Module

↓

Risk Scoring Engine

↓

SQLite Database

├─ Scan History

├─ Previous Results

↓

PDF Report Generation

↓

Dashboard Statistics

↓

Machine Learning Enhancement
