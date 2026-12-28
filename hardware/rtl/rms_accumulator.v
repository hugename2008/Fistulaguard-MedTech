module rms_accumulator (
    input wire clk,
    input wire reset,
    input wire start,
    input wire signed [15:0] sample_in,
    output reg done,
    output reg [31:0] mean_square
);

    reg [4:0] count;
    reg [35:0] sum_squares;

    wire signed [31:0] sample_extended;
    wire [31:0] square;

    assign sample_extended = {{16{sample_in[15]}}, sample_in};
    assign square = sample_extended * sample_extended;

    always @(posedge clk) begin
        if (reset) begin
            count <= 0;
            sum_squares <= 0;
            mean_square <= 0;
            done <= 0;
        end
        else begin
            done <= 0;

            if (start && count < 16) begin
                if (count == 15) begin
                    mean_square <=
                        (sum_squares + {4'b0000, square}) >> 4;

                    done <= 1;
                    count <= 0;
                    sum_squares <= 0;
                end
                else begin
                    sum_squares <= sum_squares + square;
                    count <= count + 1;
                end
            end
        end
    end

endmodule