#!/usr/bin/env python3
"""
Atelier 8 Dashboard - Backend Utilities
Purpose: Data processing and analytics
"""

import json
from datetime import datetime

class Dashboard:
    """Main dashboard analytics class"""

    def __init__(self):
        self.total_clients = 847
        self.monthly_revenue = 48500
        self.avg_order_value = 2150
        self.retention_rate = 0.94

    def calculate_annual_revenue(self):
        """Calculate annual revenue"""
        return self.monthly_revenue * 12

    def calculate_clv_ratio(self):
        """Calculate CLV to CAC ratio"""
        return 10.5

    def get_metrics(self):
        """Return all key metrics"""
        return {
            'clients': self.total_clients,
            'revenue': self.monthly_revenue,
            'avg_order': self.avg_order_value,
            'retention': self.retention_rate
        }

if __name__ == '__main__':
    dashboard = Dashboard()
    print("\n" + "="*60)
    print("ATELIER 8 DASHBOARD ANALYTICS")
    print("="*60)
    print(f"Total Clients: {dashboard.total_clients}")
    print(f"Monthly Revenue: AED {dashboard.monthly_revenue:,}")
    print(f"Annual Revenue: AED {dashboard.calculate_annual_revenue():,}")
    print(f"Average Order Value: AED {dashboard.avg_order_value}")
    print(f"Retention Rate: {dashboard.retention_rate*100}%")
    print(f"CLV:CAC Ratio: {dashboard.calculate_clv_ratio()}:1")
    print("="*60 + "\n")
