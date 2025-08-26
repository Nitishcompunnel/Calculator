function calculateValues() {
            // Get input values
            const billRate1 = parseFloat(document.querySelectorAll('.input-field')[0].value) || 0;
            const billRate2 = parseFloat(document.querySelectorAll('.input-field')[1].value) || 0;
            const clientFee = parseFloat(document.querySelectorAll('.input-field')[2].value) || 0;
            const guaranteedHours = parseFloat(document.querySelectorAll('.input-field')[3].value) || 0;
            const stHours = parseFloat(document.querySelectorAll('.input-field')[4].value) || 0;
            const otHours = parseFloat(document.querySelectorAll('.input-field')[5].value) || 0;
            const otRate = parseFloat(document.querySelectorAll('.input-field')[6].value) || 0;
            const taxableW2Rate = parseFloat(document.querySelectorAll('.input-field')[7].value) || 0;
            const nonTaxableRate = parseFloat(document.querySelectorAll('.input-field')[8].value) || 0;
            const contractWeeks = parseFloat(document.querySelectorAll('.input-field')[9].value) || 0;
            const orientationHours = parseFloat(document.querySelectorAll('.input-field')[10].value) || 0;
            const bonus = parseFloat(document.querySelectorAll('.input-field')[11].value) || 0;

            // Calculate ST Pay Rate (simplified calculation)
            const stPayRate1 = (billRate1 * 0.85 - clientFee).toFixed(2);
            const stPayRate2 = (billRate2 * 0.85).toFixed(2);
            
            // Calculate W2 ST Pay
            const w2StPay = (taxableW2Rate * guaranteedHours).toFixed(2);
            
            // Calculate Per-Diem
            const perDiem = (nonTaxableRate * guaranteedHours).toFixed(2);
            
            // Calculate Weekly Gross Pay
            const weeklyGrossPay = (parseFloat(w2StPay) + parseFloat(perDiem) + (otRate * otHours)).toFixed(2);
            
            // Calculate Gross Margins (simplified)
            const grossMargin1 = (billRate1 - taxableW2Rate - nonTaxableRate - clientFee).toFixed(2);
            const grossMargin2 = (billRate2 - taxableW2Rate - nonTaxableRate).toFixed(2);

            // Update calculated fields
            const calculatedCells = document.querySelectorAll('.calculated');
            calculatedCells[0].textContent = `$${stPayRate1}`;
            calculatedCells[1].textContent = `$${stPayRate2}`;
            calculatedCells[2].textContent = `$${grossMargin1}`;
            calculatedCells[3].textContent = `$${w2StPay}`;
            calculatedCells[4].textContent = `$${perDiem}`;
            calculatedCells[5].textContent = `$${weeklyGrossPay}`;
            calculatedCells[6].textContent = guaranteedHours;
            calculatedCells[7].textContent = guaranteedHours;
            calculatedCells[8].textContent = `$0.00`;
            calculatedCells[9].textContent = `$75.25`;
            calculatedCells[10].textContent = `$75.25`;
            calculatedCells[11].textContent = `$${grossMargin1}`;

            alert('Calculations completed! This is a demo - connect to Python backend for full functionality.');
        }

        // Add event listeners for real-time calculation
        document.querySelectorAll('.input-field').forEach(input => {
            input.addEventListener('change', calculateValues);
        });