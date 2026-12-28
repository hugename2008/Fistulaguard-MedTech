`timescale 1ns/1ps

module q412_converter_tb;

    reg signed [23:0] data_in;
    wire signed [15:0] data_out;

    integer errors;

    q412_converter uut (
        .data_in(data_in),
        .data_out(data_out)
    );

    task check_result;
        input signed [23:0] test_input;
        input signed [15:0] expected_output;
        input [200*8:1] test_name;
        begin
            data_in = test_input;
            #10;

            if (data_out !== expected_output) begin
                $display("FAIL: %0s | Input=%0d Expected=%0d Got=%0d",
                    test_name, test_input, expected_output, data_out);
                errors = errors + 1;
            end else begin
                $display("PASS: %0s", test_name);
            end
        end
    endtask

    initial begin
        errors = 0;

        check_result(24'sd98304, 16'sd6144,
                     "Positive conversion: 1.5");

        check_result(-24'sd98304, -16'sd6144,
                     "Negative conversion: -1.5");

        check_result(24'sd8, 16'sd1,
                     "Positive rounding tie");

        check_result(-24'sd8, -16'sd1,
                     "Negative rounding tie");

        check_result(24'sd7, 16'sd0,
                     "Positive rounding below tie");

        check_result(-24'sd7, 16'sd0,
                     "Negative rounding below tie");

        check_result(24'sd524272, 16'sd32767,
                     "Positive output boundary");

        check_result(-24'sd524288, -16'sd32768,
                     "Negative output boundary");

        check_result(24'sd600000, 16'sd32767,
                     "Positive saturation");

        check_result(-24'sd600000, -16'sd32768,
                     "Negative saturation");

        check_result(-24'sd8388608, -16'sd32768,
                     "Minimum 24-bit input");

        $display("------------------------------");
        $display("Total tests: 11");
        $display("Total errors: %0d", errors);

        if (errors == 0)
            $display("ALL TESTS PASSED");
        else
            $display("TESTS FAILED");

        $finish;
    end

endmodule
