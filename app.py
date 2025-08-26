from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend-backend communication

class HCCalculator:
    def __init__(self):
        self.required_fields = [
            'bill_rate_1', 'bill_rate_2', 'client_fee', 'loaded_cost', 'guaranteed_hours',
            'st_hours', 'ot_hours', 'ot_rate', 'taxable_w2_rate',
            'non_taxable_rate', 'contract_weeks', 'orientation_hours', 'bonus', 'unpaid_hours'
        ]
    
    def validate_inputs(self, inputs):
        """Validate that all required inputs are provided"""
        errors = []
        for field in self.required_fields:
            if inputs.get(field) is None or inputs.get(field) == '':
                errors.append({
                    'field': field,
                    'message': f'{field.replace("_", " ").title()} is required'
                })
        return errors
    
    def calculate_all(self, inputs):
        """Main calculation function with all formulas"""
        # Convert inputs to float for calculation
        bill_rate_1 = float(inputs.get('bill_rate_1', 0))
        bill_rate_2 = float(inputs.get('bill_rate_2', 0))
        client_fee = float(inputs.get('client_fee', 0))
        loaded_cost = float(inputs.get('loaded_cost', 15))  # Default 15%
        guaranteed_hours = float(inputs.get('guaranteed_hours', 0))
        st_hours = float(inputs.get('st_hours', 0))
        ot_hours = float(inputs.get('ot_hours', 0))
        ot_rate = float(inputs.get('ot_rate', 0))
        taxable_w2_rate = float(inputs.get('taxable_w2_rate', 0))
        non_taxable_rate = float(inputs.get('non_taxable_rate', 0))
        contract_weeks = float(inputs.get('contract_weeks', 0))
        orientation_hours = float(inputs.get('orientation_hours', 0))
        bonus = float(inputs.get('bonus', 0))
        unpaid_hours = float(inputs.get('unpaid_hours', 0))

        # Calculate ST Pay Rates: Bill Rate * (1 - Loaded Cost%) - Client Fee
        st_pay_rate_1 = bill_rate_1 * (1 - loaded_cost / 100) - client_fee
        st_pay_rate_2 = bill_rate_2 * (1 - loaded_cost / 100) - client_fee if bill_rate_2 else 0

        # Calculate Gross Margins
        gross_margin_1 = bill_rate_1 - taxable_w2_rate - non_taxable_rate - client_fee

        # Calculate OT Total
        ot_total = ot_rate * ot_hours

        # Calculate W2 ST Pay
        w2_st_pay = taxable_w2_rate * st_hours

        # Calculate Per-Diem Weekly
        per_diem_weekly = non_taxable_rate * guaranteed_hours

        # Calculate Total Hours and Remaining Hours
        total_hours = guaranteed_hours
        remaining_hours = total_hours - unpaid_hours

        # Calculate Weekly Gross Pay (Before Taxes)
        weekly_gross_pay = w2_st_pay + per_diem_weekly + ot_total

        # Orientation Calculations
        orientation_hourly_cost = taxable_w2_rate if orientation_hours > 0 else 0
        orientation_payment = orientation_hourly_cost * orientation_hours

        # During Orientation (Un-billed) - typically 0 values
        orientation_br_1 = 0
        orientation_br_2 = 0
        orientation_w2_1 = 0
        orientation_w2_2 = 0
        orientation_margin_1 = 0
        orientation_margin_2 = 0

        # After Orientation or Without Orientation
        after_br_1 = bill_rate_1
        after_br_2 = bill_rate_2
        after_w2_1 = taxable_w2_rate
        after_w2_2 = taxable_w2_rate  # Usually same rate
        after_non_taxable_1 = non_taxable_rate
        after_non_taxable_2 = non_taxable_rate

        # Total Rates
        after_total_rate_1 = after_w2_1 + after_non_taxable_1
        after_total_rate_2 = after_w2_2 + after_non_taxable_2

        # Bonus calculations (per hour bonus distribution)
        total_contract_hours = guaranteed_hours * contract_weeks
        bonus_per_hour = bonus / total_contract_hours if total_contract_hours > 0 else 0

        # Final Gross Margins
        after_margin_1 = bill_rate_1 - after_total_rate_1 - bonus_per_hour - client_fee
        after_margin_2 = bill_rate_2 - after_total_rate_2 - bonus_per_hour - client_fee if bill_rate_2 else 0

        total_margin_1 = gross_margin_1 * guaranteed_hours * contract_weeks
        total_margin_2 = after_margin_2 * guaranteed_hours * contract_weeks

        # Prepare results dictionary
        results = {
            'st_pay_rate_1': round(st_pay_rate_1, 2),
            'st_pay_rate_2': round(st_pay_rate_2, 2),
            'gross_margin_1': round(gross_margin_1, 2),
            'ot_total': round(ot_total, 2),
            'w2_st_pay': round(w2_st_pay, 2),
            'per_diem_weekly': round(per_diem_weekly, 2),
            'total_hours': round(total_hours, 2),
            'remaining_hours': round(remaining_hours, 2),
            'weekly_gross_pay': round(weekly_gross_pay, 2),
            'orientation_payment': round(orientation_payment, 2),
            'after_br_1': round(after_br_1, 2),
            'after_br_2': round(after_br_2, 2),
            'after_total_rate_1': round(after_total_rate_1, 2),
            'after_total_rate_2': round(after_total_rate_2, 2),
            'bonus_per_hour': round(bonus_per_hour, 4),
            'after_margin_1': round(after_margin_1, 2),
            'after_margin_2': round(after_margin_2, 2),
            'total_margin_1': round(total_margin_1, 2),
            'total_margin_2': round(total_margin_2, 2),
        }

        return results


hc_calculator = HCCalculator()

@app.route('/calculate', methods=['POST'])
def calculate():
    inputs = request.get_json()

    errors = hc_calculator.validate_inputs(inputs)
    if errors:
        return jsonify({'errors': errors}), 400
    
    results = hc_calculator.calculate_all(inputs)
    return jsonify(results)


if __name__ == '__main__':
    app.run(debug=True)
