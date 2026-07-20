#include<stdio.h>
int main(){
	int frames,window,i;
	printf("enter number of frames:");
	scanf("%d",&frames);
	printf("enter window size:");
	scanf("%d",&window);
	printf("\n sending frames...\n");
	for(i=1;i<=frames;i++){
		printf("frames %d sent\n",i);
		if(i%window==0){
			printf("acknowledgement received for frames up to %d\n",i);
		}
	}
	if(frames % window!=0){
		printf("acknowledgement received for frames up to %d\n",frames);
	
	}
	printf("\nAll frames sent successfully\n");
	return 0;
}
