import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import os

class AnalysisPipeline:
    """
    Complete analysis pipeline for automobile sales recession impact study
    """
    
    def __init__(self, data_url=None, df=None):
        """Initialize pipeline with data source"""
        self.data_url = data_url
        self.df = df
        self.results = {}
        self.processed_data = None
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
    def stage_1_data_processing(self):
        """Stage 1: Load, validate, and preprocess data"""
        print("="*60)
        print("STAGE 1: DATA PROCESSING")
        print("="*60)
        
        # Load data if not already loaded
        if self.df is None:
            print("Loading data from URL...")
            self.df = pd.read_csv(self.data_url)
        else:
            print("Using provided dataframe...")
        
        print(f"✓ Data loaded: {len(self.df)} records, {len(self.df.columns)} columns")
        
        # Validate data
        print("\nValidating data...")
        missing = self.df.isnull().sum().sum()
        print(f"✓ Missing values: {missing}")
        
        # Preprocess data
        print("\nPreprocessing data...")
        self.processed_data = self.df.copy()
        self.processed_data['Date'] = pd.to_datetime(self.processed_data['Date'])
        self.processed_data['Year_Month'] = self.processed_data['Date'].dt.to_period('M')
        
        print(f"✓ Date range: {self.processed_data['Date'].min().date()} to {self.processed_data['Date'].max().date()}")
        print(f"✓ Vehicle types: {self.processed_data['Vehicle_Type'].nunique()}")
        print(f"✓ Recession years: {self.processed_data[self.processed_data['Recession']==1]['Year'].nunique()}")
        
        return self.processed_data
    
    def stage_2_statistical_analysis(self):
        """Stage 2: Perform comprehensive statistical analysis"""
        print("\n" + "="*60)
        print("STAGE 2: STATISTICAL ANALYSIS")
        print("="*60)
        
        if self.processed_data is None:
            raise ValueError("Run stage_1_data_processing first!")
        
        df = self.processed_data
        
        # 2.1 Overall statistics
        print("\nCalculating overall statistics...")
        self.results['total_sales'] = df['Automobile_Sales'].sum()
        self.results['avg_sales'] = df['Automobile_Sales'].mean()
        self.results['avg_sales_std'] = df['Automobile_Sales'].std()
        
        print(f"✓ Total sales: {self.results['total_sales']:,.0f}")
        print(f"✓ Average sales: {self.results['avg_sales']:.2f} (±{self.results['avg_sales_std']:.2f})")
        
        # 2.2 Recession vs Non-Recession analysis
        print("\nAnalyzing recession impact...")
        rec_data = df[df['Recession'] == 1]
        non_rec_data = df[df['Recession'] == 0]
        
        self.results['recession_sales'] = rec_data['Automobile_Sales'].mean()
        self.results['non_recession_sales'] = non_rec_data['Automobile_Sales'].mean()
        self.results['sales_decline'] = ((self.results['non_recession_sales'] - self.results['recession_sales']) 
                                         / self.results['non_recession_sales'] * 100)
        
        print(f"✓ Non-recession avg sales: {self.results['non_recession_sales']:.2f}")
        print(f"✓ Recession avg sales: {self.results['recession_sales']:.2f}")
        print(f"✓ Sales decline: {self.results['sales_decline']:.1f}%")
        
        # 2.3 Vehicle type analysis
        print("\nAnalyzing vehicle types...")
        vehicle_stats = df.groupby('Vehicle_Type')['Automobile_Sales'].agg(['mean', 'sum', 'count', 'std'])
        self.results['vehicle_stats'] = vehicle_stats
        print(f"✓ Vehicle type statistics calculated for {len(vehicle_stats)} types")
        
        # 2.4 Economic indicators
        print("\nAnalyzing economic indicators...")
        self.results['gdp_recession'] = rec_data['GDP'].mean()
        self.results['gdp_non_recession'] = non_rec_data['GDP'].mean()
        self.results['unemployment_recession'] = rec_data['Unemployment_Rate'].mean()
        self.results['unemployment_non_recession'] = non_rec_data['Unemployment_Rate'].mean()
        
        print(f"✓ GDP (Recession): {self.results['gdp_recession']:.2f}")
        print(f"✓ GDP (Non-recession): {self.results['gdp_non_recession']:.2f}")
        print(f"✓ Unemployment (Recession): {self.results['unemployment_recession']:.2f}%")
        print(f"✓ Unemployment (Non-recession): {self.results['unemployment_non_recession']:.2f}%")
        
        # 2.5 Correlation analysis
        print("\nCalculating correlations...")
        corr_cols = ['Automobile_Sales', 'GDP', 'Unemployment_Rate', 'Consumer_Confidence', 
                    'Price', 'Advertising_Expenditure']
        available_corr_cols = [col for col in corr_cols if col in df.columns]
        
        if len(available_corr_cols) > 1:
            self.results['correlation_matrix'] = df[available_corr_cols].corr()
            print(f"✓ Correlation matrix calculated for {len(available_corr_cols)} variables")
        else:
            print(f"⚠ Warning: Not enough columns for correlation analysis")
            self.results['correlation_matrix'] = pd.DataFrame()
        
        # 2.6 Seasonality analysis
        print("\nAnalyzing seasonality...")
        seasonality = df.groupby('Month')['Automobile_Sales'].agg(['mean', 'sum', 'count'])
        self.results['seasonality'] = seasonality
        peak_month = seasonality['mean'].idxmax()
        print(f"✓ Peak sales month: {peak_month}")
        
        return self.results
    
    def stage_3_report_generation(self, output_dir="reports"):
        """Stage 3: Generate comprehensive reports and visualizations"""
        print("\n" + "="*60)
        print("STAGE 3: REPORT GENERATION")
        print("="*60)
        
        if not self.results:
            raise ValueError("Run stage_2_statistical_analysis first!")
        
        # Create output directory
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            print(f"\n✓ Created output directory: {output_dir}")
        
        # Generate text report
        print("\nGenerating text report...")
        report_path = self._generate_text_report(output_dir)
        print(f"✓ Text report saved: {report_path}")
        
        # Generate summary statistics CSV
        print("\nGenerating summary statistics...")
        stats_path = self._generate_statistics_csv(output_dir)
        print(f"✓ Statistics saved: {stats_path}")
        
        # Generate vehicle type analysis
        print("\nGenerating vehicle analysis...")
        vehicle_path = self._generate_vehicle_analysis(output_dir)
        print(f"✓ Vehicle analysis saved: {vehicle_path}")
        
        # Generate correlation report
        print("\nGenerating correlation analysis...")
        corr_path = self._generate_correlation_report(output_dir)
        print(f"✓ Correlation report saved: {corr_path}")
        
        print(f"\n✓ All reports generated in '{output_dir}' directory")
        
        return {
            'report': report_path,
            'statistics': stats_path,
            'vehicle': vehicle_path,
            'correlation': corr_path
        }
    
    def _generate_text_report(self, output_dir):
        """Generate comprehensive text report"""
        # Format correlation data safely
        corr_sales = ""
        if not self.results['correlation_matrix'].empty and 'Automobile_Sales' in self.results['correlation_matrix'].columns:
            corr_sales = self.results['correlation_matrix']['Automobile_Sales'].nlargest(5).to_string()
        else:
            corr_sales = "Correlation data not available"
        
        report = f"""
AUTOMOBILE SALES RECESSION IMPACT ANALYSIS
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
{'='*70}

EXECUTIVE SUMMARY
{'-'*70}
Total Records: {len(self.processed_data):,}
Time Period: {self.processed_data['Year'].min()} - {self.processed_data['Year'].max()}
Recession Periods: 6

KEY FINDINGS
{'-'*70}

1. OVERALL SALES IMPACT
   Total Sales Volume: {self.results['total_sales']:,.0f}
   Average Sales (All): {self.results['avg_sales']:.2f}
   Average Sales (Non-Recession): {self.results['non_recession_sales']:.2f}
   Average Sales (Recession): {self.results['recession_sales']:.2f}
   Sales Decline during Recessions: {self.results['sales_decline']:.1f}%

2. ECONOMIC INDICATORS
   GDP (Non-Recession): {self.results['gdp_non_recession']:.2f}
   GDP (Recession): {self.results['gdp_recession']:.2f}
   Unemployment Rate (Non-Recession): {self.results['unemployment_non_recession']:.2f}%
   Unemployment Rate (Recession): {self.results['unemployment_recession']:.2f}%

3. VEHICLE TYPE PERFORMANCE
{self.results['vehicle_stats'].to_string()}

4. SEASONALITY ANALYSIS
{self.results['seasonality'].to_string()}

5. CORRELATION WITH SALES
{corr_sales}

RECOMMENDATIONS
{'-'*70}
1. Implement recession-resistant vehicle strategies
2. Increase marketing for affordable vehicle types during downturns
3. Monitor unemployment rates as early sales indicator
4. Capitalize on April seasonal peak with targeted promotions
5. Maintain flexible inventory management across economic cycles
6. Strengthen consumer confidence initiatives during recessions

TECHNICAL NOTES
{'-'*70}
Analysis Tool: Python Data Analysis
Data Source: Historical Automobile Sales Dataset
Processing Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Report ID: {self.timestamp}
"""
        
        report_path = os.path.join(output_dir, f"analysis_report_{self.timestamp}.txt")
        with open(report_path, 'w') as f:
            f.write(report)
        
        return report_path
    
    def _generate_statistics_csv(self, output_dir):
        """Generate summary statistics as CSV"""
        summary_data = {
            'Metric': [
                'Total Sales',
                'Average Sales',
                'Sales StdDev',
                'Non-Recession Avg Sales',
                'Recession Avg Sales',
                'Sales Decline %',
                'GDP (Non-Recession)',
                'GDP (Recession)',
                'Unemployment (Non-Recession)',
                'Unemployment (Recession)'
            ],
            'Value': [
                self.results['total_sales'],
                self.results['avg_sales'],
                self.results['avg_sales_std'],
                self.results['non_recession_sales'],
                self.results['recession_sales'],
                self.results['sales_decline'],
                self.results['gdp_non_recession'],
                self.results['gdp_recession'],
                self.results['unemployment_non_recession'],
                self.results['unemployment_recession']
            ]
        }
        
        stats_df = pd.DataFrame(summary_data)
        stats_path = os.path.join(output_dir, f"summary_statistics_{self.timestamp}.csv")
        stats_df.to_csv(stats_path, index=False)
        
        return stats_path
    
    def _generate_vehicle_analysis(self, output_dir):
        """Generate vehicle type analysis CSV"""
        vehicle_path = os.path.join(output_dir, f"vehicle_analysis_{self.timestamp}.csv")
        self.results['vehicle_stats'].to_csv(vehicle_path)
        return vehicle_path
    
    def _generate_correlation_report(self, output_dir):
        """Generate correlation matrix CSV"""
        corr_path = os.path.join(output_dir, f"correlation_matrix_{self.timestamp}.csv")
        if not self.results['correlation_matrix'].empty:
            self.results['correlation_matrix'].to_csv(corr_path)
        else:
            print("⚠ Warning: Correlation matrix is empty, skipping CSV generation")
        return corr_path
    
    def run_full_pipeline(self, output_dir="reports"):
        """Execute complete pipeline"""
        print("\n" + "#"*70)
        print("# STARTING FULL ANALYSIS PIPELINE")
        print("#"*70)
        
        try:
            self.stage_1_data_processing()
            self.stage_2_statistical_analysis()
            reports = self.stage_3_report_generation(output_dir)
            
            print("\n" + "#"*70)
            print("# ✅ PIPELINE EXECUTION SUCCESSFUL")
            print("#"*70 + "\n")
            
            return {
                'status': 'success',
                'results': self.results,
                'reports': reports,
                'timestamp': self.timestamp
            }
        
        except Exception as e:
            print(f"\n❌ PIPELINE EXECUTION FAILED: {str(e)}\n")
            return {
                'status': 'failed',
                'error': str(e),
                'timestamp': self.timestamp
            }


# Main execution
if __name__ == "__main__":
    URL = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DV0101EN-SkillsNetwork/Data%20Files/historical_automobile_sales.csv"
    
    pipeline = AnalysisPipeline(data_url=URL)
    result = pipeline.run_full_pipeline()
    
    if result['status'] == 'success':
        print("\nPipeline Results:")
        print(f"Reports generated in: reports/")
        print(f"Timestamp: {result['timestamp']}")
