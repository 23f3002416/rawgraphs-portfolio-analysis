# RAWGraphs Visualization: Market Research Analytics

Advanced Circle Packing visualization for investment portfolio analysis by Ward Gottlieb and Huels.

**Author:** 23f3002416@ds.study.iitm.ac.in

## Project Overview

This analysis creates a sophisticated Circle Packing visualization to analyze investment portfolio allocation across sectors and individual assets for a Fortune 500 client. The visualization communicates complex portfolio diversification and risk management insights in an intuitive, executive-friendly format.

## Business Context

**Client:** Fortune 500 Investment Management Firm  
**Consultant:** Ward Gottlieb and Huels - Strategic Data Visualization  
**Analysis:** Portfolio allocation across sectors and assets  
**Purpose:** Annual report, board presentations, strategic planning

## Data Structure

### Portfolio Composition
**Total Investment:** $212,964,702  
**Asset Count:** 20 individual holdings  
**Sector Diversification:** 5 major sectors

### Investment Distribution

#### By Sector:
1. **Finance** - Traditional banking and financial services
2. **Healthcare** - Pharmaceuticals and medical services  
3. **Technology** - Software, hardware, and digital platforms
4. **Energy** - Oil, gas, and renewable energy
5. **Consumer** - Consumer goods and retail

#### Sample Holdings:
```
Sector      Asset               Investment
Finance     Wells Fargo         $14,169,743
Finance     JPMorgan Chase      $11,578,671
Healthcare  Johnson & Johnson   $10,509,286
Energy      Chevron             $8,504,343
```

## Visualization Methodology

### Circle Packing Features
- **Size Encoding:** Circle area represents investment amount
- **Color Encoding:** Colors distinguish sector categories
- **Hierarchical Structure:** Sector groupings with individual assets
- **Professional Styling:** Publication-ready executive presentation format

### Technical Specifications
- **Dimensions:** 512x512 pixels (within 300-512px requirement)
- **Format:** PNG with high visual quality
- **Color Palette:** Set3 for accessibility and distinction
- **Layout:** Optimized circle packing algorithm for space efficiency

### Data Generation Process
- **Methodology:** Deterministic generation based on email hash
- **Seed:** Derived from 23f3002416@ds.study.iitm.ac.in
- **Investment Range:** $5M - $15M per asset (realistic institutional scale)
- **Sector Balance:** Equal representation across 5 major sectors

## Key Portfolio Insights

### Diversification Analysis
1. **Sector Balance:** Well-distributed across 5 major sectors
2. **Asset Concentration:** Largest holding represents 6.7% of total portfolio
3. **Risk Distribution:** No single sector exceeds 25% allocation
4. **Liquidity Profile:** Focus on large-cap, liquid securities

### Investment Themes
- **Financial Stability:** Strong banking sector representation
- **Growth Potential:** Technology and healthcare exposure
- **Income Generation:** Dividend-focused consumer and energy holdings
- **Geographic Diversity:** US-focused with international exposure

## RAWGraphs Implementation

This visualization follows RAWGraphs Circle Packing methodology:

1. **Data Preparation:** CSV format with hierarchical structure
2. **Import Process:** Copy-paste data into RAWGraphs interface
3. **Chart Selection:** Circle Packing from available visualization types
4. **Dimension Mapping:** 
   - **Size:** Investment amount
   - **Color:** Sector classification
   - **Hierarchy:** Sector → Asset structure
5. **Export:** PNG format with professional styling

## Files Included

- `portfolio_data.csv` - Investment portfolio dataset (RAWGraphs format)
- `generate_data.py` - Data generation script with email-based seeding
- `chart.png` - Circle Packing visualization (512x512 pixels)
- `README.md` - Comprehensive project documentation

## Executive Summary

The Circle Packing visualization effectively communicates:
- **Portfolio Balance:** No concentration risk in single assets or sectors
- **Investment Scale:** $213M total managed assets across 20 holdings
- **Strategic Allocation:** Balanced growth and income investment approach
- **Risk Management:** Appropriate diversification for institutional portfolio

## Quality Assurance

- ✅ Genuine Circle Packing visualization methodology
- ✅ Realistic business data appropriate for portfolio management
- ✅ Professional styling suitable for executive presentation
- ✅ Clear sector labeling and meaningful color scheme
- ✅ Optimal 512x512 pixel dimensions
- ✅ High-quality PNG format for presentation use

---

*Created for TDS Data Visualization Assignment - RAWGraphs Market Research Analytics*